"""Draws the pictures that learners put on their pages in Word for IGCSE ICT: images/word-igcse/pic-*.svg, and the same as .png files for Word in files/word-igcse/. The names and sizes are in DRAWN in
js/word-igcse.js. Our own drawings, 100 units for 1 cm. Run: python3 scripts/make_word_igcse_pics.py (the .png files need rsvg-convert)"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT, FILES = ROOT / "images" / "word-igcse", ROOT / "files" / "word-igcse"
PNG = {"balloon", "lantern", "snail"}   # those of the exam task and the practice papers


def r(x, y, w, h, f, rx=0, more=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" {more}/>'


def c(x, y, q, f, more=""):
    return f'<circle cx="{x}" cy="{y}" r="{q}" fill="{f}" {more}/>'


def e(x, y, a, b, f, more=""):
    return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" {more}/>'


def d(path, f="none", s="none", w=0, more=""):
    return f'<path d="{path}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {more}/>'


def t(x, y, s, size, f="#1f2937", anchor="middle", b=False):
    return f'<text x="{x}" y="{y}" font-family="Arial, Liberation Sans, sans-serif" font-size="{size}" fill="{f}" text-anchor="{anchor}"{" font-weight=" + chr(34) + "bold" + chr(34) if b else ""}>{s}</text>'


def save(name, w, h, *parts):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w * 100} {h * 100}" width="{w * 100}" height="{h * 100}">' + "".join(parts) + "</svg>\n"
    (OUT / f"pic-{name}.svg").write_text(svg, encoding="utf-8")
    if name in PNG:
        subprocess.run(["rsvg-convert", "-w", str(w * 118), "-o", str(FILES / f"{name}.png"), str(OUT / f"pic-{name}.svg")], check=True)


def bars(name, title, data, colours, top):
    p = [r(0, 0, 1000, 600, "#ffffff"), r(4, 4, 992, 592, "none", 0, 'stroke="#64748b" stroke-width="4"'), t(500, 66, title, 40, b=True)]
    for k in range(5):
        y = 480 - k * 90
        p += [d(f"M130 {y}H960", s="#cbd5e1", w=3), t(112, y + 12, str(round(top * k / 4)), 30, anchor="end")]
    for k, (n, v) in enumerate(data):
        x = 130 + (k + 0.5) * 830 / len(data)
        p += [r(x - 55, 480 - v / top * 360, 110, v / top * 360, colours[k % len(colours)]), t(x, 526, n, 30)]
    save(name, 10, 6, *p)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    import math
    dial = [d(f"M{300 + 200 * math.sin(a):.0f} {300 - 200 * math.cos(a):.0f}L{300 + 226 * math.sin(a):.0f} {300 - 226 * math.cos(a):.0f}", s="#1f2937", w=14 if k % 3 == 0 else 7) for k in range(12) for a in [k * math.pi / 6]]
    save("watch", 6, 6, c(300, 300, 296, "#b45309"), c(300, 300, 270, "#fbbf24"), c(300, 300, 244, "#fffbeb"), *dial, d("M300 300L216 214", s="#1f2937", w=18), d("M300 300L404 176", s="#1f2937", w=11), d("M300 300V440", s="#c2410c", w=5), c(300, 300, 16, "#1f2937"))
    save("tram", 9, 6, r(0, 0, 900, 600, "#bae6fd"), c(130, 110, 56, "#fde047"), r(0, 430, 900, 170, "#64748b"), d("M0 540H900M0 566H900", s="#e2e8f0", w=8), *[r(x, 250 - h, 90, h + 180, f) for x, h, f in ((20, 60, "#94a3b8"), (120, 110, "#cbd5e1"), (690, 130, "#94a3b8"), (790, 40, "#cbd5e1"))],
         d("M400 170L470 60M470 60H640", s="#1f2937", w=8), d("M150 170H700Q800 180 820 330V500H150z", "#b91c1c"), r(150, 390, 670, 28, "#fde68a"), *[r(x, 210, 104, 130, "#e0f2fe", 10) for x in (186, 310, 434)], r(560, 210, 90, 270, "#7f1d1d", 8), r(572, 222, 66, 130, "#e0f2fe", 6), d("M680 210H720Q768 214 784 340H680z", "#e0f2fe"), c(792, 446, 24, "#fef08a"), t(350, 459, "RIVER LINE", 36, "#ffffff", b=True), *[c(x, 510, 40, "#1f2937") + c(x, 510, 16, "#cbd5e1") for x in (250, 360, 620, 730)])
    save("tower", 6, 8, r(0, 0, 600, 800, "#a5b4fc"), c(480, 120, 50, "#f8fafc"), d("M0 640Q160 560 320 640T600 620V800H0z", "#3f6212"), r(200, 260, 200, 480, "#c2410c"), d("M170 270L300 70L430 270z", "#1e3a8a"), c(300, 58, 14, "#fbbf24"), c(300, 370, 78, "#fffbeb", 'stroke="#1f2937" stroke-width="10"'), d("M300 370V312M300 370L340 392", s="#1f2937", w=11), r(180, 480, 240, 22, "#7c2d12"), r(262, 620, 76, 120, "#451a03", 38), r(270, 526, 60, 60, "#fde68a", 6), *[d(f"M200 {y}H400", s="#9a3412", w=3) for y in (462, 600)])
    save("plan", 10, 7, r(0, 0, 1000, 700, "#f8fafc"), r(40, 40, 920, 620, "#ffffff", 0, 'stroke="#1f2937" stroke-width="12"'), d("M40 330H420M540 330H960M420 40V230M420 330V660M700 330V480M700 580V660", s="#1f2937", w=10), r(60, 60, 340, 250, "#dbeafe"), r(446, 60, 494, 250, "#fef3c7"), r(60, 350, 340, 290, "#dcfce7"), r(446, 350, 234, 290, "#fee2e2"), r(726, 350, 214, 290, "#ede9fe"),
         t(230, 196, "Workshop", 46), t(693, 196, "Long hall", 46), t(230, 510, "Garden", 46), t(563, 510, "Cafe", 46), t(833, 510, "Tickets", 46), r(790, 650, 90, 24, "#f8fafc"))
    save("cellar", 8, 6, r(0, 0, 800, 600, "#171c26"), d("M0 0H800L640 130H160z", "#10141c"), d("M0 600L160 440H640L800 600z", "#1f2633"), r(160, 130, 480, 310, "#1b212d"), *[r(500 + k * 32, 410 - k * 38, 140 - k * 32 + 0, 30 + k * 38, "#2b3444") for k in range(4)], d("M330 130V190", s="#4b5563", w=6), c(330, 220, 60, "#4d3f1c"), c(330, 220, 30, "#8a7433"), r(200, 330, 110, 110, "#33291f"), d("M200 330L310 440M310 330L200 440", s="#3f3427", w=6), c(390, 400, 38, "#262d3a"), d("M390 400V376M390 400L406 408", s="#59657a", w=5))
    save("balloon", 6, 8, r(0, 0, 600, 800, "#bfdbfe"), e(110, 130, 80, 30, "#ffffff"), e(500, 420, 90, 32, "#ffffff"), d("M0 720Q150 640 300 710T600 690V800H0z", "#4d7c0f"), d("M320 60C170 60 90 170 110 290C125 390 230 470 270 530H370C410 470 515 390 530 290C550 170 470 60 320 60z", "#dc2626"), d("M320 60C250 60 210 170 220 290C228 390 280 470 295 530H345C360 470 412 390 420 290C430 170 390 60 320 60z", "#fde047"), d("M276 530L286 600M364 530L354 600", s="#1f2937", w=6), r(270, 600, 100, 74, "#92400e", 10), d("M270 624H370M270 648H370", s="#78350f", w=5), d("M370 604L470 586L450 616L474 640L370 628z", "#15803d"), c(306, 588, 18, "#fcd34d"), c(338, 590, 16, "#a16207"))
    save("lantern", 5, 7, r(0, 0, 500, 700, "#312e81"), c(80, 90, 5, "#ffffff"), c(410, 60, 6, "#ffffff"), c(430, 250, 4, "#ffffff"), c(60, 330, 5, "#ffffff"), d("M20 60Q250 10 480 90", s="#78350f", w=16), d("M250 44V150", s="#fde68a", w=6), r(180, 150, 140, 30, "#b45309", 8), e(250, 330, 170, 160, "#f97316"), e(250, 330, 110, 158, "#fdba74"), e(250, 330, 46, 156, "#ffedd5"), r(180, 478, 140, 30, "#b45309", 8), *[d(f"M{x} 508V{y}", s="#fbbf24", w=8) for x, y in ((205, 600), (235, 640), (265, 640), (295, 600))], d("M340 90C370 70 400 80 410 96C390 110 360 112 340 90z", "#65a30d"))
    save("snail", 8, 5, r(0, 0, 800, 500, "#ecfccb"), r(0, 400, 800, 100, "#65a30d"), *[d(f"M{x} 402L{x + 10} {380 - x % 23}L{x + 22} 402z", "#4d7c0f") for x in range(20, 800, 58)], d("M120 410Q160 340 300 350H560Q600 340 612 250Q640 190 690 220Q736 262 716 340Q700 412 610 414z", "#fcd34d", "#b45309", 6), c(370, 250, 150, "#c2410c", 'stroke="#7c2d12" stroke-width="8"'), d("M370 250C370 220 410 220 412 256C414 306 340 312 326 256C314 190 390 150 440 190C500 240 470 350 380 352", s="#fed7aa", w=18), d("M650 214L632 130M692 222L712 140", s="#b45309", w=10), c(630, 122, 16, "#1f2937"), c(714, 132, 16, "#1f2937"), d("M676 330Q700 340 712 320", s="#7c2d12", w=7), r(300, 60, 130, 74, "#ffffff", 6, 'stroke="#1f2937" stroke-width="5"'), t(365, 116, "7", 60, b=True))
    bars("visitors", "Visitors in spring", [("March", 420), ("April", 650), ("May", 880), ("June", 790)], ["#1d4ed8"], 1000)
    bars("stalls", "Lanterns sold", [("Red", 32), ("Blue", 18), ("Gold", 45), ("Green", 25)], ["#b91c1c", "#1d4ed8", "#b45309", "#15803d"], 60)
    save("tickets", 10, 6, r(0, 0, 1000, 600, "#ffffff"), r(4, 4, 992, 592, "none", 0, 'stroke="#64748b" stroke-width="6"'), r(4, 4, 992, 74, "#e2e8f0"), *[c(44 + k * 40, 42, 13, f) for k, f in enumerate(("#ef4444", "#f59e0b", "#22c55e"))], r(180, 20, 620, 44, "#ffffff", 22), t(206, 53, "larkmere-clocks.example/tickets", 27, "#475569", "start"), t(500, 156, "Larkmere Clock Museum", 46, "#1e3a8a", b=True), *[q for k, (a, b) in enumerate([("Day ticket", "6.50"), ("Night tour", "12.00"), ("Family ticket", "15.00")]) for q in (r(140, 200 + k * 84, 720, 68, "#eff6ff", 10), t(170, 246 + k * 84, a, 34, anchor="start"), t(690, 246 + k * 84, b, 34, anchor="end", b=True), r(720, 212 + k * 84, 122, 44, "#1d4ed8", 8), t(781, 245 + k * 84, "Buy", 28, "#ffffff"))], t(500, 520, "We are closed on Tuesdays.", 30, "#475569"))
    print("drew 11 pictures")


if __name__ == "__main__":
    sys.exit(main())
