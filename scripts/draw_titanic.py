"""Draws the bow of the wreck of the Titanic for Archery Quiz (images/archery-titanic.webp). Our own drawing: no photo is used.
Run: python3 scripts/draw_titanic.py   (needs Playwright with Chromium, and Pillow)"""
import io, math, os, random
from PIL import Image
from playwright.sync_api import sync_playwright

R = random.Random(1912); W, H = 1000, 760
deck = lambda x: 150 + 44 * ((x - 120) / 880) ** .8 if x > 120 else 150   # the top edge of the hull. The bow is at the left
stem = lambda y: 120 + (y - 150) * .13   # the front edge
hull = "M118 146C300 176 620 196 1000 200L1000 760L205 760C178 560 140 320 118 146Z"
def rust():   # rusticles: the long icicles of rust that hang from the steel
    out = ""
    for y0, n, long in ((0, 120, 120), (118, 60, 80), (250, 46, 90)):
        for _ in range(n):
            x = R.uniform(135, 990); y = deck(x) + y0 + R.uniform(0, 8); k = R.uniform(.25, 1) ** 2 * long + 10; w = R.uniform(2, 8)
            if x < stem(y + k) + 6: continue
            out += '<path fill="%s" opacity="%.2f" d="M%.0f %.0fC%.0f %.0f %.0f %.0f %.0f %.0fC%.0f %.0f %.0f %.0f %.0f %.0fZ"/>' % (R.choice(("#8a4a22", "#a65f2c", "#6b3518", "#b97a3e", "#57301c")), R.uniform(.35, .85), x - w, y, x - w, y + k * .5, x - 1, y + k * .8, x, y + k, x + 1, y + k * .8, x + w, y + k * .5, x + w, y)
    return out
def rail():
    top, mid, posts = [], [], ""
    for i in range(0, 47):
        x = 122 + i * 19; y = deck(x); sag = 7 * math.sin(i * 1.7) * (i % 9 > 5); broken = i in (17, 18, 31, 32, 33)
        if not broken: posts += "M%.0f %.0fL%.0f %.0f" % (x, y, x + sag * .5, y - 40 + abs(sag))
        for l, h in ((top, 40), (mid, 21)): l.append(("M" if broken or i == 0 or i - 1 in (17, 18, 31, 32, 33) else "L") + "%.0f %.0f" % (x + sag * .5, y - h + abs(sag) * h / 40))
    drips = "".join("M%.0f %.0fq%.0f %.0f 1 %.0f" % (x, deck(x) - 40, R.uniform(-3, 3), 9, R.uniform(8, 26)) for x in (R.uniform(126, 980) for _ in range(75)))
    return '<path fill="none" stroke="#6d5a47" stroke-width="5" d="%s"/><path fill="none" stroke="#87705a" stroke-width="5" stroke-linecap="round" d="%s%s"/><path fill="none" stroke="#a65f2c" stroke-width="4" stroke-linecap="round" opacity=".8" d="%s"/>' % (posts, "".join(top), "".join(mid), drips)
ports = "".join('<g><circle cx="%.0f" cy="%.0f" r="12" fill="#7d5b3d"/><circle cx="%.0f" cy="%.0f" r="8" fill="#041420"/><path fill="none" stroke="#c99a6a" stroke-width="2" opacity=".6" d="M%.0f %.0fa10 10 0 0 1 14-7"/></g>' % (x, y, x, y, x - 9, y - 2) for row, x0 in ((92, 330), (206, 300), (318, 330)) for k, x in enumerate(range(x0, 990, 58)) for y in (deck(x) + row,) if (k * 7 + row) % 5)
plates = "".join('<path fill="none" stroke="#0c2230" stroke-width="3" opacity=".55" d="M%.0f %.0fQ560 %.0f 1000 %.0f"/>' % (stem(y) + 4, y, y + 40, y + 46) for y in range(205, 760, 56)) + "".join('<path stroke="#0c2230" stroke-width="2.500" opacity=".4" d="M%.0f %.0fv56"/>' % (x + (k % 2) * 50, 190 + k * 56 + (x - 120) * .05) for k in range(10) for x in range(230, 1000, 100)).replace(".500", ".5")
anchor = '<g transform="translate(232 262) rotate(4)"><ellipse rx="27" ry="21" fill="#06151f"/><path fill="none" stroke="#54402f" stroke-width="13" stroke-linecap="round" d="M0 0L6 76"/><path fill="none" stroke="#6b503a" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" d="M-36 56Q-30 86 6 88Q42 86 46 54"/><path fill="#8a6446" d="M-46 60l10-24 16 24zM34 58l14-25 10 27z"/></g>'
SVG = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>
<linearGradient id="h" x1="0" x2="1" y1="0" y2=".35"><stop offset="0" stop-color="#7f8f8c"/><stop offset=".12" stop-color="#5b6f72"/><stop offset=".5" stop-color="#344e59"/><stop offset="1" stop-color="#1b3647"/></linearGradient>
<linearGradient id="d" x1="0" x2="0" y1="0" y2="1"><stop offset=".15" stop-color="#06263c" stop-opacity="0"/><stop offset=".85" stop-color="#052138" stop-opacity=".8"/></linearGradient>
<linearGradient id="far" x1="0" x2="1"><stop offset=".5" stop-color="#07436a" stop-opacity="0"/><stop offset="1" stop-color="#07436a" stop-opacity=".55"/></linearGradient>
<filter id="n" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".018 .05" numOctaves="5" seed="4"/><feColorMatrix values="0 0 0 0 .55  0 0 0 0 .29  0 0 0 0 .13  2.600 0 0 0 -1.150"/></filter>
<filter id="g" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".7" numOctaves="2" seed="9"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 .05  0 0 0 0 .08  0 1.400 0 0 -.560"/></filter>
<filter id="r" x="-.05" y="-.05" width="1.1" height="1.1"><feTurbulence type="fractalNoise" baseFrequency=".05" numOctaves="2" seed="2"/><feDisplacementMap in="SourceGraphic" scale="7"/></filter><clipPath id="c"><path d="{hull}"/></clipPath></defs>
<g filter="url(#r)"><path fill="none" stroke="#4d5f63" stroke-width="15" stroke-linecap="round" d="M640 186L520 20"/><path fill="none" stroke="#7a8a88" stroke-width="4" stroke-linecap="round" d="M634 180L517 20"/><path fill="none" stroke="#3a4d55" stroke-width="3" d="M520 20Q560 120 770 190M522 24Q380 90 230 160"/>
<path fill="#31485270" d="M700 190v-58h210v62z"/><path fill="#3f5760" d="M730 190v-50h42v50zM800 192v-76h120v80z"/><path fill="#0a1f2c" d="M816 130h22v24h-22zM850 130h22v24h-22zM884 130h22v24h-22z"/>
<path fill="url(#h)" d="{hull}"/><g clip-path="url(#c)"><rect width="{W}" height="{H}" filter="url(#n)" opacity=".75"/>{plates}</g>
<path fill="none" stroke="#b9c4bd" stroke-width="7" stroke-linecap="round" opacity=".75" d="M118 146C140 320 178 560 205 760"/><path fill="none" stroke="#98a59f" stroke-width="8" d="M118 148C300 178 620 198 1000 202"/>
{rail()}{anchor}{ports}</g>
<g clip-path="url(#c)"><g filter="url(#r)">{rust()}</g><text transform="translate(330 236) rotate(2.500) skewX(-3)" font-family="Georgia, 'Liberation Serif', serif" font-weight="700" font-size="50" letter-spacing="15" fill="#e8dcc0" opacity=".88">TITANIC</text><rect width="{W}" height="{H}" filter="url(#g)" opacity=".5"/><rect width="{W}" height="{H}" fill="url(#d)"/><rect width="{W}" height="{H}" fill="url(#far)"/></g></svg>'''.replace("2.600", "2.6").replace("1.150", "1.15").replace("1.400", "1.4").replace(".560", ".56").replace("2.500", "2.5")

if __name__ == "__main__":
    with sync_playwright() as pw:
        b = pw.chromium.launch(); p = b.new_page(viewport={"width": W, "height": H}); p.set_content('<body style="margin:0;background:transparent">' + SVG); shot = p.screenshot(omit_background=True); b.close()
    Image.open(io.BytesIO(shot)).convert("RGBA").resize((800, 608), Image.LANCZOS).save(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "images", "archery-titanic.webp"), quality=78, method=6)
