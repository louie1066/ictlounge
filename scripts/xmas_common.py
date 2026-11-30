"""Shared helpers for the v2 Christmas guide diagrams."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kitchenlib import *  # noqa

OUT = Path(__file__).resolve().parent.parent / "images"
ALTDIR = Path(__file__).resolve().parent


class Guide:
    def write_sparse(self):
        """Write only the diagrams that exist: gives {step number: (file, alt)} in the JSON."""
        data = {"id": self.gid, "image": self.slug + ".svg", "image_alt": self.main_alt,
                "diagrams": {str(n): [self.steps[n][0], self.steps[n][1]] for n in sorted(self.steps)}}
        (ALTDIR / f"v2_{self.gid}.json").write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
        print(self.gid, sorted(self.steps))

    def __init__(self, gid):
        self.gid = gid
        self.slug = gid + "-v2"
        self.steps = {}
        self.main_alt = ""
        self.texts = {}

    def main(self, title, desc, body, cap=None, sub=None):
        self.main_alt = desc
        (OUT / f"{self.slug}.svg").write_text(scene(self.slug, title, desc, body, None, cap, sub), encoding="utf-8")

    def step(self, n, title, desc, text, body, cap=None, sub=None):
        fn = f"{self.slug}-step{n}"
        (OUT / f"{fn}.svg").write_text(scene(fn, title, desc, body, n, cap, sub), encoding="utf-8")
        self.steps[n] = (fn + ".svg", desc, text)

    def write(self):
        ns = sorted(self.steps)
        assert ns == list(range(1, len(ns) + 1)), ns
        data = {"id": self.gid, "image": self.slug + ".svg", "image_alt": self.main_alt,
                "steps": [self.steps[n][2] for n in ns],
                "step_images": [self.steps[n][0] for n in ns],
                "step_image_alts": [self.steps[n][1] for n in ns]}
        (ALTDIR / f"v2_{self.gid}.json").write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
        print(self.gid, len(ns), "steps")


def orange(cx, cy, r=28):
    return (E(cx, cy, r, r, "#fb923c", "#c2410c", 2.5)
            + E(cx - r * .3, cy - r * .35, r * .3, r * .2, "#ffffff88", "none", 0)
            + "".join(E(cx + dx * r / 28, cy + dy * r / 28, 1.6, 1.6, "#c2410c", "none", 0) for dx, dy in
                      [(-8, 6), (6, 9), (10, -4), (-4, -10), (-14, -2), (2, 2), (14, 8)]))


def sugar_bowl(x, y, w=86):
    dots = "".join(E(x + 12 + (i * 17) % (w - 20), y + 8 + (i * 7) % 18, 1.6, 1.6, "#94a3b8", "none", 0) for i in range(14))
    return bowl(x, y, w, 46, "#ffffff", 0.85, items=dots)


def turkey(cx, cy, s=1.0, fill="url(#k-gold)", edge="#8a4a14", shine=True, legs=True):
    out = [E(cx, cy, 92 * s, 56 * s, fill, edge, 2.5)]
    if shine:
        out.append(E(cx - 14 * s, cy - 18 * s, 54 * s, 20 * s, "#ffffff55", "none", 0))
    out += [P(f"M{cx - 72 * s} {cy - 4 * s} Q{cx - 44 * s} {cy + 30 * s} {cx - 14 * s} {cy + 36 * s}", stroke=edge, sw=1.8, op=.6),
            P(f"M{cx + 72 * s} {cy - 4 * s} Q{cx + 44 * s} {cy + 30 * s} {cx + 14 * s} {cy + 36 * s}", stroke=edge, sw=1.8, op=.6)]
    if legs:
        for sg in (-1, 1):
            tx, ty, ex, ey = cx + sg * 54 * s, cy + 26 * s, cx + sg * 92 * s, cy + 62 * s
            out += [E(tx, ty, 28 * s, 19 * s, fill, edge, 2, -sg * 25), L(tx + sg * 12 * s, ty + 12 * s, ex, ey, edge, 15 * s), L(tx + sg * 12 * s, ty + 12 * s, ex, ey, "#d9822b" if "gold" in fill else fill, 11 * s),
                    E(ex + sg * 3 * s, ey + 1 * s, 6 * s, 6 * s, "#fffbeb", edge, 1.5)]
    return "".join(out)


RAW = "#f6c9b6"


def veg(x0, x1, y):
    """Chopped onion, carrot and celery pieces lying on the floor of a tin (drawn at height y)."""
    out = []
    for i, xx in enumerate(range(int(x0), int(x1), 16)):
        k = i % 3
        if k == 0:
            out.append(E(xx, y, 8, 6, "#f5e6c8", "#a8896a", 1.2))
        elif k == 1:
            out.append(R(xx - 7, y - 4, 14, 8, "#fb923c", "#c2410c", 1, 3))
        else:
            out.append(R(xx - 7, y - 3, 14, 6, "#86efac", "#15803d", 1, 3))
    return "".join(out)


def potato_chunk(cx, cy, s=1.0, seed=1, fill="url(#k-potato)", stroke="#a16207"):
    return blob(cx, cy, 14 * s, 11 * s, seed, fill, stroke, 1.6, .16, 8)


def kpaper(x, y, w=60, h=12):
    return R(x, y, w, h, "#ffffff", "#94a3b8", 1.5, 2) + L(x + 6, y + h / 2, x + w - 6, y + h / 2, "#e2e8f0", 2)


def foil_tent(x, y, w, h):
    return (P(f"M{x} {y} Q{x + w * .25} {y - h} {x + w / 2} {y - h} Q{x + w * .75} {y - h} {x + w} {y}Z", "url(#k-foil)", "#94a3b8", 2.5)
            + P(f"M{x + w * .3} {y - h * .55} L{x + w * .38} {y - h * .1}", stroke="#cbd5e1", sw=2)
            + P(f"M{x + w * .62} {y - h * .55} L{x + w * .7} {y - h * .1}", stroke="#cbd5e1", sw=2))


def gloves(x, y, s=1.0):
    return (R(x, y, 34 * s, 46 * s, "#f59e0b", "#92400e", 2, 8 * s) + R(x + 4 * s, y + 38 * s, 26 * s, 12 * s, "#b45309", "#92400e", 1.5, 3)
            + R(x - 6 * s, y + 10 * s, 12 * s, 22 * s, "#f59e0b", "#92400e", 2, 6))
