"""Draws the ten pictures a learner can insert in Word Basic Section 6 into images/word-pics/ (100 units = 1 cm). Run: python3 scripts/make_word_pics.py
Names and sizes are the same as PICS in js/word-course.js. All of them are our own drawings. Use a new name for a redraw (browsers keep the old file)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "images" / "word-pics"
SIZES = {"cat": (6, 6), "frog": (8, 6), "lighthouse": (6, 8), "boat": (12, 8), "tree": (6, 7), "flower": (5, 6), "kite": (6, 8), "bicycle": (9, 6), "apple": (5, 5), "sun": (5, 5)}
INK = "#1f2937"


def el(x, y, rx, ry, f, extra=""):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" {extra}/>'


def path(d, f="none", s=None, w=8, extra=""):
    return f'<path d="{d}" fill="{f}"' + (f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else "") + f" {extra}/>"


def back(name, f):
    w, h = SIZES[name]
    return f'<rect width="{w * 100}" height="{h * 100}" fill="{f}"/>'


P = {}
P["cat"] = [back("cat", "#fde9d0"), el(300, 560, 210, 30, "#e8c9a0"), path("M430 500C540 490 560 400 520 330", s="#6b7280", w=34), path("M170 550C150 400 220 330 300 330S450 400 430 550Z", "#6b7280"), el(300, 470, 62, 80, "#e5e7eb"),
            path("M185 200L175 70L265 130ZM415 200L425 70L335 130Z", "#6b7280"), path("M198 160L195 105L238 135ZM402 160L405 105L362 135Z", "#f9a8b4"), el(300, 230, 135, 118, "#6b7280"), el(300, 280, 62, 44, "#e5e7eb"),
            el(245, 215, 26, 30, "#facc15"), el(355, 215, 26, 30, "#facc15"), el(245, 215, 9, 24, INK), el(355, 215, 9, 24, INK), path("M286 258h28l-14 16z", "#f472b6"), path("M300 274v14M300 288c-10 14-30 12-34 0M300 288c10 14 30 12 34 0", s=INK, w=5),
            path("M225 268L130 250M225 284L130 294M375 268L470 250M375 284L470 294", s="#f8fafc", w=5), el(240, 548, 42, 22, "#e5e7eb"), el(360, 548, 42, 22, "#e5e7eb")]
P["frog"] = [back("frog", "#d7f0f7"), el(400, 500, 340, 74, "#2f855a"), path("M420 500L760 455L760 545Z", "#d7f0f7"), path("M400 500L80 480M400 500L200 560M400 500L520 570", s="#276749", w=5),
             path("M190 470C120 470 110 380 190 340C240 320 280 360 270 420ZM610 470C680 470 690 380 610 340C560 320 520 360 530 420Z", "#4d9e2e"), el(400, 380, 170, 125, "#65b741"), el(400, 420, 110, 82, "#e6f4c8"),
             el(400, 250, 160, 100, "#65b741"), el(305, 165, 52, 52, "#65b741"), el(495, 165, 52, 52, "#65b741"), el(305, 160, 34, 34, "#ffffff"), el(495, 160, 34, 34, "#ffffff"), el(308, 162, 16, 18, INK), el(492, 162, 16, 18, INK),
             path("M290 270C340 325 460 325 510 270", s="#2f5d1b", w=8), el(378, 232, 6, 5, "#2f5d1b"), el(422, 232, 6, 5, "#2f5d1b"), el(280, 268, 20, 12, "#f6a5a5"), el(520, 268, 20, 12, "#f6a5a5"),
             path("M265 440C230 480 225 495 190 500M265 440C250 480 258 495 240 512M265 440C275 480 290 490 290 510M535 440C570 480 575 495 610 500M535 440C550 480 542 495 560 512M535 440C525 480 510 490 510 510", s="#4d9e2e", w=20)]
P["lighthouse"] = [back("lighthouse", "#bfe3f5"), el(110, 130, 70, 28, "#ffffff"), el(160, 112, 60, 30, "#ffffff"), path("M350 190L600 120V260L350 215Z", "#fff3a3"), path("M0 640C80 620 120 660 200 640S360 620 430 645S540 625 600 640V800H0Z", "#2b7bb0"), path("M120 700C150 610 220 600 300 598S460 615 490 700C500 740 110 740 120 700Z", "#7b8794"),
                   path("M235 240H365L400 620H200Z", "#ffffff"), path("M227 325H373L381 415H219ZM211 505H389L398 595H202Z", "#d64545"), f'<rect x="215" y="218" width="170" height="24" rx="4" fill="{INK}"/>', '<rect x="250" y="150" width="100" height="70" fill="#ffe066"/>', path("M283 150V220M317 150V220", s=INK, w=6),
                   path("M235 152H365L300 88Z", "#d64545"), path("M300 88V62", s=INK, w=8), '<rect x="278" y="440" width="44" height="50" rx="22" fill="#334e68"/>', path("M272 620V575a28 28 0 0 1 56 0V620Z", "#334e68"), path("M40 735c30-16 50-16 80 0s50 16 80 0M400 750c30-16 50-16 80 0s50 16 80 0", s="#8ecae6", w=9)]
P["boat"] = [back("boat", "#cfeaf7"), el(1040, 120, 62, 62, "#ffd43b"), el(560, 130, 90, 34, "#ffffff"), el(620, 108, 72, 38, "#ffffff"), '<rect y="560" width="1200" height="240" fill="#2f86bd"/>', path("M430 620c40-20 70-20 110 0s70 20 110 0M880 700c40-20 70-20 110 0s70 20 110 0M560 740c40-20 70-20 110 0s70 20 110 0", s="#a6d8f0", w=10),
             path("M790 130V560", s="#6b4423", w=16), path("M770 160V500H560Z", "#ffffff", "#c9d6df", 5), path("M812 200V500H990Z", "#e8590c", "#b8450a", 5), path("M560 540H1020C1000 620 950 650 900 650H680C620 650 580 610 560 540Z", "#8b4a2b"), path("M566 562H1014", s="#ffffff", w=12),
             '<rect y="600" width="350" height="34" fill="#8d6e53"/>', path("M50 634V800M170 634V800M300 634V800", s="#6d5340", w=26), '<path d="M80 390H260L240 600H100Z" fill="#5c6670"/>', '<rect x="66" y="362" width="208" height="34" rx="8" fill="#3e4750"/>', path("M135 420L142 575M170 420V575M205 420L198 575", s="#3e4750", w=8),
             path("M90 362C100 300 150 330 160 300S230 310 250 362Z", "#e9ecef"), path("M120 360L108 300L150 322Z", "#f03e3e"), '<rect x="190" y="296" width="34" height="66" rx="6" fill="#74b816" transform="rotate(14 207 330)"/>']
P["tree"] = [back("tree", "#e3f4fb"), path("M0 590C150 560 450 560 600 590V700H0Z", "#8bc34a"), path("M265 620C285 520 280 440 265 380H335C320 440 315 520 340 620Z", "#8b5e3c"), path("M300 460L390 370M298 500L215 400", s="#8b5e3c", w=20),
             el(190, 330, 125, 105, "#2f9e44"), el(410, 330, 125, 105, "#2f9e44"), el(300, 220, 165, 150, "#37b24d"), el(300, 350, 130, 90, "#37b24d"), *[el(x, y, 20, 20, "#e03131") for x, y in ((220, 180), (340, 150), (160, 330), (300, 290), (420, 320), (380, 240))]]
P["flower"] = [back("flower", "#fff6e0"), path("M250 560C240 460 255 400 250 300", s="#2b8a3e", w=20), path("M250 470C180 470 130 430 120 380C190 380 240 410 250 470ZM252 430C320 425 365 390 375 340C310 345 262 375 252 430Z", "#40c057"),
               *[f'<ellipse cx="250" cy="112" rx="48" ry="82" fill="#e64980" transform="rotate({a} 250 205)"/>' for a in range(0, 360, 45)], el(250, 205, 56, 56, "#ffd43b"), *[el(250 + x, 205 + y, 6, 6, "#e67700") for x, y in ((-20, -12), (18, -20), (0, 6), (-22, 20), (24, 16), (2, -34))], path("M140 560H360", s="#8b5e3c", w=24)]
P["kite"] = [back("kite", "#d3ecfa"), el(110, 640, 90, 32, "#ffffff"), el(180, 620, 70, 36, "#ffffff"), el(500, 110, 78, 28, "#ffffff"), path("M320 50L490 250L320 500L150 250Z", "#f03e3e"), path("M320 50L490 250H320Z", "#fab005"), path("M320 500L150 250H320Z", "#228be6"), path("M320 50V500M150 250H490", s=INK, w=8),
             path("M320 500C260 560 380 610 320 670S360 760 300 790", s=INK, w=7), *[path(f"M{x} {y}l-46-24v48zM{x} {y}l46-24v48z", c) for x, y, c in ((305, 555, "#fab005"), (345, 622, "#40c057"), (318, 700, "#e64980"))]]
P["bicycle"] = [back("bicycle", "#eef7e4"), '<rect y="500" width="900" height="100" fill="#b7d8a0"/>', *[el(x, 390, 130, 130, "none", f'stroke="{INK}" stroke-width="20"') + el(x, 390, 14, 14, INK) + path(f"M{x} 270V510M{x - 120} 390H{x + 120}M{x - 85} 305L{x + 85} 475M{x + 85} 305L{x - 85} 475", s="#9aa5b1", w=4) for x in (220, 680)],
                path("M220 390L340 210H610L440 390ZM440 390L340 210L318 160M610 210L680 390M610 210L592 130", s="#e8590c", w=20), path("M270 150H370", s=INK, w=26), path("M592 130H540M592 130C650 120 670 140 660 175", s=INK, w=16), el(440, 390, 34, 34, "#495057"), path("M440 390L475 455M455 455H500", s=INK, w=12)]
P["apple"] = [back("apple", "#fff9db"), path("M250 150C180 95 75 130 75 260C75 380 160 465 215 450C240 442 260 442 285 450C340 465 425 380 425 260C425 130 320 95 250 150Z", "#e03131"), path("M130 210C140 175 165 160 190 160", s="#ffc9c9", w=20), path("M250 155C248 110 262 80 285 55", s="#6b4423", w=16), path("M268 105C300 50 365 45 400 60C385 110 325 135 268 105Z", "#40c057")]
P["sun"] = [back("sun", "#d3ecfa"), *[f'<path d="M250 40L278 118H222Z" fill="#f59f00" transform="rotate({a} 250 250)"/>' for a in range(0, 360, 30)], el(250, 250, 118, 118, "#ffd43b"), el(212, 230, 12, 16, INK), el(288, 230, 12, 16, INK), path("M195 278C220 320 280 320 305 278", s=INK, w=10), el(178, 270, 16, 10, "#ff922b"), el(322, 270, 16, 10, "#ff922b")]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (w, h) in SIZES.items():   # width and height in pixels too, so that every browser and Word know the shape
        (OUT / f"{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w * 50}" height="{h * 50}" viewBox="0 0 {w * 100} {h * 100}">{"".join(P[name])}</svg>\n', encoding="utf-8")
    print("wrote", len(SIZES), "pictures in images/word-pics")
