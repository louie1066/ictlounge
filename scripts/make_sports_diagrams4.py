"""Extra diagram for step 2 of the bench press guide: the hooks and safety arms seen from the side.

Run from the project folder:  python3 -I scripts/make_sports_diagrams4.py
Writes images/bench-press-safely-step2b.svg and prints its alt text (the same text as the SVG's <desc>).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_sports_diagrams as M  # noqa: E402
from make_sports_diagrams import (R, L, C, P, T, lines, leader, side_lifter, save, arrow,  # noqa: E402
                                  INK, GREY, TEAL, RED, ARM_C, STEEL)

ARM_DARK = "#92400e"


def bench_step_arms_side():
    body = [T(260, 22, "The hooks and safety arms, seen from the side", 14, bold=True, fill=TEAL)]
    parts = side_lifter()                       # floor, bench, lifter (head on the left), as in the other side views
    # The lifter is drawn paler, so the orange arm in front of the body still reads clearly.
    body += parts[:4] + ['<g opacity="0.55">'] + parts[4:] + ["</g>"]

    # Rack upright at the head end of the bench, with its foot plate
    body += [R(70, 56, 14, 206, "#a8a29e", "#57534e", 2, 2), R(50, 256, 54, 6, "#a8a29e", "#57534e", 2, 2)]

    # Hook: sticks out from the upright over the lifter's face, with a lip at the end
    body += [R(84, 104, 40, 6, "#78716c", "#44403c", 1.5, 2), R(119, 95, 6, 15, "#78716c", "#44403c", 1.5, 2)]

    # Safety arm: sticks out from the upright along the side of the lifter, just below the bar's lowest point
    body += [R(84, 170, 178, 9, ARM_C, ARM_DARK, 2, 2)]

    # Path of the bar: a dashed curve from the hooks down to the chest, with an arrow head
    sx, sy, cx, cy, ex, ey = 114, 90, 152, 62, 197, 139
    body += [f'<path d="M{sx} {sy} Q{cx} {cy} {ex} {ey}" fill="none" stroke="#64748b" stroke-width="2.5" '
             f'stroke-dasharray="6 5" stroke-linecap="round"/>']
    dx, dy = ex - cx, ey - cy
    n = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / n, dy / n
    tipx, tipy = ex + ux * 5, ey + uy * 5
    bx, by = tipx - ux * 12, tipy - uy * 12
    body += [f'<polygon points="{tipx:.1f},{tipy:.1f} {bx - uy * 6:.1f},{by + ux * 6:.1f} {bx + uy * 6:.1f},{by - ux * 6:.1f}" fill="#64748b"/>']

    # Bar, drawn end-on: on the hooks (start) and at its lowest point on the chest
    body += [C(104, 95, 9, fill=STEEL, stroke=INK, sw=3)]
    body += [C(205, 151, 9, fill=STEEL, stroke=INK, sw=3), C(205, 151, 3, fill=RED, stroke=RED, sw=1)]

    # Numbered dots
    def dot(x, y, n):
        return [C(x, y, 12, fill=TEAL, stroke="#ffffff", sw=2), T(x, y + 5, str(n), 13, bold=True, fill="#ffffff")]
    body += dot(104, 68, 1) + dot(226, 124, 2) + dot(150, 146, 3)

    body += lines(170, 48, ["1  Hooks: the bar starts here",
                            "2  Lowest point: the bar touches your chest",
                            "3  Safety arms: just below the lowest point"], 13, 20, anchor="start", bold=True)
    body += [T(260, 296, "Set both arms at the same height. Plates are left out so the arms show.", 13, fill="#475569")]
    desc = ("A lifter lying on a flat bench seen from the side, with the head next to a tall rack upright. "
            "A hook sticks out from the upright just above the lifter's face and holds the bar, marked 1, where the bar starts. "
            "A curved line leads from the hook to the lifter's chest, where the bar is shown at its lowest point, touching the chest, marked 2. "
            "An orange safety arm sticks out from the upright along the side of the lifter, a little below the bar's lowest point, marked 3. "
            "Text underneath says to set both arms at the same height and that the plates are left out so the arms show.")
    save("bench-press-safely-step2b.svg", "Hooks and safety arms from the side", desc, 520, 306, body)
    print(desc)


if __name__ == "__main__":
    bench_step_arms_side()
