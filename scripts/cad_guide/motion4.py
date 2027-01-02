"""Guide 4: checks the fits and the moving parts of the finished examples (models.json from shots.py) with the geometry engine of the 3D
CAD Designer, as motion3.py does for guide 3. Every line must say "clear" or "blocked" as its text says.
    python3 scripts/cad_guide/motion4.py SHOTS --guide=4          (the built site must be on localhost:8123)"""
import json
import math
import pathlib
import sys

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import shots as S
import projects4 as P

M = json.loads((pathlib.Path(sys.argv[1]) / "models.json").read_text())
with sync_playwright() as pw:
    page = S.Tool(pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"])).page
    model = lambda p: {s["key"]: o for s, o in zip(p["bench"].shapes, M[p["slug"]]["shapes"])}
    volume = lambda l: page.evaluate("l => __core.stl(l).volume", l)
    over = lambda a, b: round(volume([a]) + volume([b]) - volume([a, b]), 2)

    def at(o, d=(0, 0, 0), rot=None):
        o = json.loads(json.dumps(o))
        o["pos"] = [p + q for p, q in zip(o["pos"], d)]
        if rot is not None:
            o["rot"] = list(rot)
        return o

    def tell(name, want, values):
        hit = [round(v, 2) for v in values if abs(v) > .05]
        ok = not hit if want == "clear" else len(hit) == len(list(values))
        print("OK  " if ok else "FAIL", name, want, "" if ok else values)

    d = model(P.DRAWER)
    parts = list(d.values())
    tell("drawer: all parts apart", "clear", [over(a, b) for i, a in enumerate(parts) for b in parts[i + 1:]])
    tell("drawer: short walls slide up and out", "clear", [max(over(d[s], at(d[o], (0, 0, z))) for s in ("LONG", "DRAWER") for o in ("S1", "S2")) for z in range(0, 51, 5)])
    tell("drawer: short wall cannot move sideways by 1", "blocked", [over(d["LONG"], at(d["S1"], (x, 0, 0))) for x in (-1, 1)])
    d = model(P.REMOTE)
    a = math.radians(15)
    tell("remote: in and out of the pocket", "clear", [over(d["STAND"], at(d["remote"], (0, math.sin(a) * v, math.cos(a) * v))) for v in range(0, 61, 5)])
    tell("remote: 1.5 to the side", "blocked", [over(d["STAND"], at(d["remote"], (x, 0, 0))) for x in (-1.5, 1.5)])
    print("     middle of the remote", [round(v, 2) for v in d["remote"]["pos"]])
    d = model(P.KNOB)
    tell("knob: on and off", "clear", [over(d["PANEL"], at(d["KNOB"], (0, 0, z))) for z in range(0, 15)])
    tell("knob: turned by 10", "blocked", [over(d["PANEL"], at(d["KNOB"], rot=(0, 0, r))) for r in (-10, 10)])
    d = model(P.TRAYS)
    tell("trays: linked", "clear", [over(d[x], d[y]) for x, y in ("AB", "AC", "BC")])
    tell("trays: pot up", "clear", [max(over(d[x], at(d["C"], (0, 0, z))) for x in "AB") for z in range(0, 31, 3)])
    tell("trays: pot pulled by 1", "blocked", [max(over(d[x], at(d["C"], v)) for x in "AB") for v in ((1, 0, 0), (0, 1, 0), (-1, 0, 0))])
    pieces = lambda l: page.evaluate("l => __core.stl(l).pieces", l)      # the numbers in the tests of the guide
    k, t = model(P.KNOB), list(d.values())
    print("     pieces: knob turned by 10:", pieces([k["PANEL"], at(k["KNOB"], rot=(0, 0, 10))]), " pot 1 to the right:", pieces([d["A"], d["B"], at(d["C"], (1, 0, 0))]), " pot 30 up:", pieces([d["A"], d["B"], at(d["C"], (0, 0, 30))]))
    whole = M[P.OWN["slug"]]["shapes"][0]["children"]      # lying on its side: hook, desk, band
    hook, desk, band = (next(o for o in whole if o["type"] == t and (t == "group" or o["size"][0] == w)) for t, w in (("group", 0), ("box", 90), ("box", 35)))
    tell("hook 2: desk and band", "clear", [over(hook, desk), over(hook, band), over(desk, band)])
    path = [(21, 16.6)] + [(x, 16.6) for x in range(60, -1, -5)] + [(0, y) for y in range(16, -1, -2)]
    tell("hook 2: band goes in over the lip", "clear", [over(hook, at(band, (x, y, 0))) + over(desk, at(band, (x, y, 0))) for x, y in path])
    tool = S.Tool(page.context.browser)      # version 1 is not in models.json: build it again and read the message
    tool.do(next(s for s in P.OWN["steps"] if s["do"] == "goal"))
    tool.page.evaluate("document.querySelector('[data-do=stl]').click()")
    print("     hook 1, headband above the lip:", tool.page.locator("[data-status]").inner_text())
