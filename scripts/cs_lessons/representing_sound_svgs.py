"""Draw the SVG diagrams for the Representing Sound lesson. Usage: python3 representing_sound_svgs.py OUTDIR
The wave is made up for this lesson. samples_table() gives the eight values used in the lesson's table."""
import math
import sys

FONT = "<style>text{font-family:Verdana,Arial,sans-serif}</style>"
BLUE, DARK, GREY, GREEN, LIGHT = "#1d4ed8", "#1f2937", "#4b5563", "#15803d", "#d1d5db"


def wave(t):
    """Height of the sound wave from 0 to 1, for a time t from 0 to 1 (same formula as js/soundwave.js)."""
    return 0.5 + 0.29 * math.sin(2 * math.pi * 1.5 * t + 0.2) + 0.17 * math.sin(2 * math.pi * 3 * t + 0.4)


def level(t, bits):
    return round(wave(t) * (2 ** bits - 1))


def samples_table(n=8, bits=4):
    return [(i + 1, level((i + 0.5) / n, bits), format(level((i + 0.5) / n, bits), f"0{bits}b")) for i in range(n)]


def svg(title, desc, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300" role="img" aria-labelledby="t d">\n'
            f'<title id="t">{title}</title>\n<desc id="d">{desc}</desc>\n{FONT}\n'
            f'<rect width="400" height="300" fill="#ffffff"/>\n' + "\n".join(body) + "\n</svg>\n")


def text(x, y, s, size=17, fill=DARK, anchor="middle", bold=False):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{fill}"'
            f'{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}>{s}</text>')


def curve(x0, y0, w, h, colour, width, dash=""):
    pts = " ".join(f"{x0 + w * k / 160:.1f},{y0 + h * (1 - wave(k / 160)):.1f}" for k in range(161))
    return f'<polyline points="{pts}" fill="none" stroke="{colour}" stroke-width="{width}"{dash}/>'


def steps(x0, y0, w, h, n, bits):
    d = []
    for i in range(n):
        y = y0 + h * (1 - level((i + 0.5) / n, bits) / (2 ** bits - 1))
        d.append(f'{"M" if i == 0 else "L"}{x0 + w * i / n:.1f} {y:.1f} H{x0 + w * (i + 1) / n:.1f}')
    return f'<path d="{" ".join(d)}" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linejoin="round"/>'


def sampling():
    x0, y0, w, h, n = 60, 48, 325, 180, 8
    b = [text(200, 28, "Eight samples of a sound wave", 18, bold=True)]
    for v in (0, 5, 10, 15):
        y = y0 + h * (1 - v / 15)
        b += [f'<path d="M{x0} {y:.1f} H{x0 + w}" stroke="{LIGHT}" stroke-width="1.5"/>', text(x0 - 8, y + 6, v, 17, GREY, "end")]
    b.append(curve(x0, y0, w, h, GREY, 2.5))
    for i, v, _ in samples_table(n):
        x, y = x0 + w * (i - 0.5) / n, y0 + h * (1 - v / 15)
        b += [f'<path d="M{x:.1f} {y0 + h} V{y:.1f}" stroke="{BLUE}" stroke-width="2.5"/>',
              f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="{BLUE}"/>', text(round(x, 1), y0 + h + 24, i, 17)]
    b += [f'<path d="M{x0} {y0} V{y0 + h} H{x0 + w}" fill="none" stroke="{DARK}" stroke-width="2.5"/>',
          text(222, 282, "Sample number (time)"),
          f'<text transform="translate(20 {y0 + h / 2}) rotate(-90)" text-anchor="middle" font-size="17" fill="{DARK}">Height</text>']
    vals = ", ".join(str(v) for _, v, _ in samples_table(n))
    return svg("Sampling a sound wave", "A smooth sound wave is measured at eight equal gaps of time. Each measurement is "
               f"marked with a dot. The heights are {vals}, on a scale from 0 to 15.", b)


def pair(title, desc, top, bottom, grid):
    b = [text(200, 26, title, 18, bold=True)]
    for (label, n, bits), y0 in ((top, 58), (bottom, 176)):
        x0, w, h = 16, 368, 80
        b.append(text(x0, y0 - 9, label, 17, anchor="start"))
        if grid:
            for v in range(2 ** bits):
                y = y0 + h * (1 - v / (2 ** bits - 1))
                b.append(f'<path d="M{x0} {y:.1f} H{x0 + w}" stroke="{LIGHT}" stroke-width="1"/>')
        else:
            b.append(f'<path d="M{x0} {y0 + h} H{x0 + w}" stroke="{LIGHT}" stroke-width="1.5"/>')
        b += [curve(x0, y0, w, h, GREY, 2, ' stroke-dasharray="5 4"'), steps(x0, y0, w, h, n, bits)]
    b += [f'<path d="M20 282 H50" stroke="{GREY}" stroke-width="2.5" stroke-dasharray="5 4"/>', text(56, 288, "Real sound", 17, anchor="start"),
          f'<path d="M210 282 H240" stroke="{BLUE}" stroke-width="3.5"/>', text(246, 288, "Recording", 17, anchor="start")]
    return svg(title, desc, b)


if __name__ == "__main__":
    out = sys.argv[1]
    open(f"{out}/sound-sampling-wave.svg", "w").write(sampling())
    open(f"{out}/sound-sample-rate.svg", "w").write(pair("Changing the sample rate",
        "The same sound wave recorded twice. With 6 samples in one second the recording is a few wide steps that miss much of "
        "the wave. With 30 samples in one second the steps are narrow and follow the wave closely.",
        ("6 samples in one second", 6, 6), ("30 samples in one second", 30, 6), False))
    open(f"{out}/sound-sample-resolution.svg", "w").write(pair("Changing the sample resolution",
        "The same sound wave recorded twice. With 2 bits for each sample there are only 4 height levels, so the recording does "
        "not match the wave well. With 4 bits there are 16 height levels, and the recording is much closer to the wave.",
        ("2 bits: 4 height levels", 30, 2), ("4 bits: 16 height levels", 30, 4), True))
    print(samples_table())
