"""remove-mould-window-seal diagrams (v123)."""
import sys, math, random
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from aqualib import *

W = writer("remove-mould-window-seal")
res = {}
CAP = lambda s: T(260, 290, s, 14, "middle", True, INK)
MOULD = "#1f2937"


def spots(x0, x1, y, n, seed=2, r=(2, 4.5)):
    rr = random.Random(seed)
    return "".join(circ(rr.uniform(x0, x1), y + rr.uniform(-5, 5), rr.uniform(*r), MOULD) for _ in range(n))


def window(x, y, w, h, seal_h=22):
    o = R(x, y, w, h, "#f8fafc", "#94a3b8", 4, 6) + R(x + 16, y + 16, w - 32, h - 16 - 16 - seal_h, "#dbeafe", "#94a3b8", 3)
    o += R(x + 16, y + h - 16 - seal_h, w - 32, seal_h, "#9ca3af", "#475569", 2.5, 4)
    return o


def bottle(x, y, col, capcol, label):
    return R(x, y, 70, 110, col, "#475569", 3, 14) + R(x + 22, y - 20, 26, 22, capcol, "#475569", 2.5, 4) + T(x + 35, y + 64, label, 13, "middle", True, INK)


# 0 main
b = [window(40, 60, 440, 200), spots(70, 450, 216, 16), spots(70, 450, 220, 12, 5, (1.5, 3)),
     lab(300, 216, 300, 276, ["Rubber seal with mould"], "middle", below=True),
     T(260, 150, "Window", 16, "middle", True, "#64748b")]
res[0] = W(0, "Remove mould from a window seal", "A window with a pale blue glass pane and a grey rubber seal strip along the bottom. Dark mould spots are scattered along the seal.", b)

# 3 never mix cleaning products
b = [bottle(70, 120, "#bbf7d0", "#047857", "Cleaner A"), bottle(380, 120, "#fde68a", "#b45309", "Cleaner B"),
     P("M260 94 L300 160 L220 160Z", "#fee2e2", RED, 5), T(260, 150, "!", 34, "middle", True, RED), T(260, 214, "+", 56, "middle", True, INK),
     T(260, 250, "Never mix cleaning products", 15, "middle", True, RED), T(260, 270, "The fumes can be toxic", 13, "middle", False, MUTE)]
res[3] = W(3, "Never mix cleaning products", "Two cleaning bottles with a red crossed-out circle containing a plus sign between them. A note says never to mix cleaning products because the fumes can be toxic.", b)

# 6 scrub gently along the seal
brush = f'<g transform="translate(220 128) rotate(20)">' + R(0, 0, 110, 14, "#92400e", "#451a03", 1.5, 7) + R(-30, -2, 36, 20, "#a16207", "#451a03", 1.5, 3) + "".join(L(-28 + 5 * k, 18, -28 + 5 * k, 30, "#d6a96a", 2) for k in range(7)) + "</g>"
b = [R(30, 170, 460, 40, "#9ca3af", "#475569", 2.5, 6), spots(260, 470, 190, 14, 3), brush,
     arrow(196, 232, 150, 232, TEAL, 3.5), arrow(236, 232, 282, 232, TEAL, 3.5), T(210, 256, "Scrub gently", 14, "middle", True, TEAL),
     T(110, 150, "Clean seal", 13, "middle", True, GREEN), T(400, 150, "Mouldy seal", 13, "middle", True, RED),
     CAP("Scrub along the seal with an old toothbrush") if False else ""]
b = [x for x in b if x]
res[6] = W(6, "Scrub gently along the seal", "A grey rubber window seal with an old toothbrush scrubbing along it. The left part is clean and the right part still has dark mould spots, and arrows show the brush moving back and forth.", b)

# 8 dry it completely and keep the window open
towel_ = R(100, 150, 130, 40, "#fde68a", "#a16207", 2.5, 8) + "".join(L(112, 160 + 10 * k, 218, 160 + 10 * k, "#d6a93a", 1.5) for k in range(3))
openwin = P("M350 70 L440 52 L440 200 L350 216Z", "#dbeafe", "#94a3b8", 4) + P("M350 70 L350 216", "none", "#475569", 5)
b = [R(30, 176, 300, 34, "#9ca3af", "#475569", 2.5, 6), towel_, arrow(110, 232, 70, 232, TEAL, 3.5), arrow(150, 232, 190, 232, TEAL, 3.5), T(130, 256, "Dry it completely", 14, "middle", True, TEAL),
     openwin, arrow(420, 244, 372, 244, "#38bdf8", 4), arrow(420, 262, 372, 262, "#38bdf8", 4), T(400, 284, "Keep the window open until it is dry", 13, "middle", True, MUTE),
     T(440, 224, "Fresh air", 13, "middle", True, "#0369a1") if False else ""]
b = [x for x in b if x]
res[8] = W(8, "Dry the seal and keep the window open", "A cloth wiping dry along a clean grey rubber window seal with arrows, and an open window beside it with arrows showing fresh air coming in.", b)

save_alts("mould_alts.json", res)
