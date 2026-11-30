"""Aquarium diagrams. Run: python3 -I scripts/make_aquarium_diagrams.py"""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bikelib import *  # noqa

OUT = Path(__file__).resolve().parent.parent / "images"
WATER = "#bfdbfe"
HOSE = "#0f6b6b"


def tank(x, y, w, h, level, gravel=True):
    p = [R(x, y + h - level, w, level, WATER, WATER, 0)]
    if gravel:
        p.append(R(x + 2, y + h - 16, w - 4, 14, "#d6c9a8", "#d6c9a8", 0))
        for i in range(8):
            p.append(C(x + 12 + i * (w - 24) / 7, y + h - 9, 2.5, "#a8a07f", "#a8a07f", 1))
    p.append(R(x, y, w, h, "none", INK, 4))
    return p


def scene():
    p = [T(260, 24, "Start the siphon: bulb or pump method", 16, bold=True)]
    # table
    p += [R(14, 192, 250, 12, "#e2e8f0", INK, 2), L(30, 204, 30, 340, INK, 3), L(248, 204, 248, 340, INK, 3), L(10, 340, 510, 340, "#94a3b8", 3)]
    p += tank(24, 70, 230, 122, 98)
    # gravel tube (vertical, into gravel) and hose over the wall to the bucket
    p += [R(112, 44, 16, 134, "#e2e8f0", "#64748b", 2, 4), R(106, 160, 28, 18, "#e2e8f0", "#64748b", 2, 4)]
    p += [P("M120 46 L120 34 Q120 28 130 28 L330 28 Q342 28 342 40 L342 252", stroke=HOSE, sw=9, cap="butt")]
    # bulb
    p += ['<ellipse cx="292" cy="28" rx="20" ry="14" fill="#fecaca" stroke="#b91c1c" stroke-width="3"/>']
    p += [T(292, 8, "Squeeze bulb", 12, bold=True, fill=RED)]
    # bucket
    p += [P("M300 252 L310 336 L382 336 L392 252 Z", fill="#e2e8f0", stroke=INK, sw=3), P("M304 300 L308 336 L384 336 L388 300 Z", fill=WATER, stroke="none", sw=0)]
    p += [arrow(342, 200, 342, 240, TEAL, 4)]
    # flow arrows in tank
    p += [arrow(120, 140, 120, 168, TEAL, 3)]
    # labels
    p += [T(36, 62, "Aquarium", 13, "start", True),
          T(142, 112, "Keep this end", 12, "start", True), T(142, 128, "under the water", 12, "start", True),
          T(358, 120, "Water flows down,", 12, "start", True), T(358, 136, "so the bucket must", 12, "start", True), T(358, 152, "be lower than the tank", 12, "start", True),
          T(280, 322, "Bucket", 13, "end", True)]
    p += [T(30, 366, "Squeeze the bulb (or work the pump) several times until water runs through the hose,", 12, "start"),
          T(30, 384, "then let go. It keeps running by itself.", 12, "start")]
    return p


def fill_method():
    p = [T(260, 418, "No bulb? Fill the tube with water first", 16, bold=True)]
    # three mini panels
    for i, x0 in enumerate((10, 180, 350)):
        p.append(R(x0, 432, 160, 150, "#f8fafc", "#cbd5e1", 2, 8))
        p.append(C(x0 + 18, 450, 12, TEAL, TEAL, 1)); p.append(T(x0 + 18, 455, str(i + 1), 13, bold=True, fill="#ffffff"))
    # panel 1: tube and hose fully under water
    x = 10
    p += [R(x + 20, 470, 120, 70, WATER, WATER, 0), R(x + 20, 470, 120, 70, "none", INK, 3)]
    p += [P(f"M{x+44} 478 L{x+44} 520 L{x+110} 520", stroke=HOSE, sw=7, cap="round"), R(x + 40, 488, 10, 34, "#e2e8f0", "#64748b", 1, 3)]
    for bx, by in ((x + 100, 500), (x + 112, 490), (x + 104, 480)):
        p.append(C(bx, by, 3, "none", "#64748b", 1.5))
    p += [T(x + 80, 560, "Sink the tube and hose", 12, bold=True), T(x + 80, 574, "until no air is left", 12, bold=True)]
    # panel 2: thumb over the hose end
    x = 180
    p += [P(f"M{x+30} 470 Q{x+30} 520 {x+80} 520", stroke=HOSE, sw=8, cap="butt")]
    p += [f'<ellipse cx="{x+92}" cy="520" rx="18" ry="12" fill="#fcd9b6" stroke="#b45309" stroke-width="3"/>']
    p += [T(x + 80, 560, "Cover the hose end", 12, bold=True), T(x + 80, 574, "with your thumb", 12, bold=True)]
    p += [T(x + 80, 466, "Water stays inside", 11, "middle")]
    # panel 3: lower into bucket
    x = 350
    p += [P(f"M{x+20} 470 L{x+20} 462 Q{x+20} 456 {x+30} 456 L{x+100} 456 Q{x+112} 456 {x+112} 466 L{x+112} 506", stroke=HOSE, sw=8, cap="butt")]
    p += [P(f"M{x+86} 510 L{x+90} 548 L{x+142} 548 L{x+146} 510 Z", fill="#e2e8f0", stroke=INK, sw=2.5)]
    p += [arrow(x + 112, 480, x + 112, 506, TEAL, 3)]
    p += [T(x + 80, 560, "Lower the end into the", 12, bold=True), T(x + 80, 574, "bucket, then let go", 12, bold=True)]
    return p


def main():
    sc = scene()
    body = [sc[0], '<g transform="translate(0 36)">'] + sc[1:] + ["</g>", '<g transform="translate(0 30)">'] + fill_method() + ["</g>"]
    body += [R(14, 632, 492, 40, "#fee2e2", RED, 2, 8), T(260, 657, "Never start a siphon by sucking on the hose: tank water carries bacteria", 12, bold=True, fill=RED)]
    desc = ("How to start an aquarium siphon. Top: a gravel tube stands in the tank with its lower end under the water and a hose goes over the tank wall to a bucket on the floor, lower than the tank. A squeeze bulb on the hose is squeezed several times until water flows. Bottom, if there is no bulb, three steps: sink the tube and hose in the tank until no air is left, cover the hose end with your thumb, then lower the end into the bucket and let go. A red warning says never to start a siphon by sucking on the hose.")
    name = "do-an-aquarium-water-change-start-siphon.svg"
    (OUT / name).write_text(doc(name[:-4], "How to start the siphon", desc, 520, 690, body), encoding="utf-8")
    (Path(__file__).resolve().parent / "aquarium_alts.json").write_text(json.dumps({name: desc}, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
