"""Our own video, sound and animated images for PowerPoint for IGCSE ICT (Section 5), made here so there is no licence to check. Run: python3 scripts/make_powerpoint_igcse_media.py

Writes to images/powerpoint-media/ (the slide editor loads a clip only when somebody plays it):
  marble-run.mp4, wind-turbine.mp4, puppet-show.mp4         silent H.264 videos, 640 x 360
  finish-bell.mp3, train-whistle.mp3, drum-beat.mp3         short sounds
  spinning-wheel.gif, hot-chocolate.gif                     animated images
  the same names with .svg                                  the first picture of each video and animated image, for the slides (js/powerpoint-igcse.js, MEDIA), and speaker.svg
The files of the exam task are copied to files/powerpoint-igcse/. Every drawing is an SVG that depends on the time, so the first picture on a slide is the same as the first picture of the clip.
Needs numpy, playwright with Google Chrome, and ffmpeg. The sounds follow scripts/make_html2_media.py."""
import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

ROOT = Path(__file__).resolve().parent.parent
OUT, FILES = ROOT / "images" / "powerpoint-media", ROOT / "files" / "powerpoint-igcse"
RATE, FPS = 44100, 20
INK = "#1f2937"


def svg(w, h, *parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">' + "".join(parts) + "</svg>"


def ball(x, y, r, col, spin=0):
    dx, dy = r * 0.55 * math.cos(spin), r * 0.55 * math.sin(spin)
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}" stroke="{INK}" stroke-width="2.5"/><circle cx="{x + dx:.1f}" cy="{y + dy:.1f}" r="{r * 0.28:.1f}" fill="#ffffff" opacity="0.85"/>'


# ---------- The marble run: a marble rolls down four ramps and into a cup ----------
RAMPS = [((60, 92), (520, 132)), ((580, 172), (120, 212)), ((60, 252), (470, 290))]
PATH = [(76, 78), (520, 116), (552, 158), (120, 196), (88, 238), (470, 274), (548, 316)]   # where the middle of the marble goes


def along(points, part):   # the place after this part (0 to 1) of the way
    lens = [math.dist(a, b) for a, b in zip(points, points[1:])]
    go = max(0, min(1, part)) * sum(lens)
    for (a, b), n in zip(zip(points, points[1:]), lens):
        if go <= n:
            return a[0] + (b[0] - a[0]) * go / n, a[1] + (b[1] - a[1]) * go / n
        go -= n
    return points[-1]


def marble_run(t):
    x, y = along(PATH, (t - 0.3) / 4.9)
    p = ['<rect width="640" height="360" fill="#e0f2fe"/>', '<rect y="336" width="640" height="24" fill="#a16207"/>']
    p += [f'<rect x="{px}" y="{py}" width="12" height="{336 - py}" fill="#94a3b8"/>' for px, py in ((76, 60), (560, 100), (300, 90))]
    p += [f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="#b45309" stroke-width="13" stroke-linecap="round"/>' for a, b in RAMPS]
    p += ['<path d="M582 118v46M58 200v46" stroke="#7c2d12" stroke-width="9" stroke-linecap="round"/>', '<circle cx="610" cy="54" r="24" fill="#fbbf24"/>', ball(x, y, 13, "#dc2626", x / 13), '<path d="M506 292h84l-10 44h-64z" fill="#16a34a" stroke="#14532d" stroke-width="3"/>']
    return svg(640, 360, *p)


def wind_turbine(t):
    p = ['<rect width="640" height="360" fill="#bfdbfe"/>', '<path d="M0 270C160 214 300 292 640 236V360H0z" fill="#65a30d"/>', f'<ellipse cx="{120 + t * 16:.1f}" cy="70" rx="56" ry="18" fill="#ffffff"/>', f'<ellipse cx="{470 + t * 16:.1f}" cy="104" rx="70" ry="20" fill="#ffffff"/>']
    for x, y, s, turn in ((330, 120, 1.0, 72), (126, 178, 0.55, 88), (526, 170, 0.6, 80)):
        p.append(f'<path d="M{x - 7 * s} {y + 170 * s}L{x - 3 * s} {y}h{6 * s}L{x + 7 * s} {y + 170 * s}z" fill="#f8fafc" stroke="#475569" stroke-width="2"/>')
        p += [f'<path d="M{x} {y}q{12 * s} {-40 * s} 0 {-100 * s}q{-9 * s} {50 * s} 0 {100 * s}z" fill="#f8fafc" stroke="#475569" stroke-width="2" transform="rotate({t * turn + k * 120 + 20:.1f} {x} {y})"/>' for k in range(3)]
        p.append(f'<circle cx="{x}" cy="{y}" r="{8 * s}" fill="#475569"/>')
    return svg(640, 360, *p)


def puppet_show(t):
    gap = 250 * max(0, min(1, (t - 0.4) / 1.6))   # the curtains open
    jump = abs(math.sin(max(0, t - 2) * 5)) * 16
    p = ['<rect width="640" height="360" fill="#1e3a5f"/>', '<rect x="60" y="50" width="520" height="250" fill="#fde68a"/>', '<circle cx="500" cy="100" r="30" fill="#f97316"/>']
    for x, col, up in ((250, "#2563eb", jump), (390, "#be123c", 16 - jump if t > 2 else 0)):
        y = 190 - up
        p.append(f'<path d="M{x - 34} {y + 120}l10 -76h48l10 76z" fill="{col}" stroke="{INK}" stroke-width="3"/><circle cx="{x}" cy="{y + 16}" r="30" fill="#fcd9b6" stroke="{INK}" stroke-width="3"/><path d="M{x - 11} {y + 10}v5M{x + 11} {y + 10}v5M{x - 12} {y + 26}q12 10 24 0" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    for side in (0, 1):
        x0 = 60 - gap if not side else 320 + gap
        p.append("".join(f'<rect x="{x0 + k * 65:.1f}" y="50" width="65" height="250" fill="{("#b91c1c", "#991b1b")[k % 2]}"/>' for k in range(4)))
    p += ['<path d="M0 0H640V360H0zM60 50V300H580V50z" fill="#7c2d12" fill-rule="evenodd"/>', '<path d="M60 50q26 40 52 0q26 40 52 0q26 40 52 0q26 40 52 0q26 40 52 0q26 40 52 0q26 40 52 0q26 40 52 0q26 40 52 0q26 40 52 0z" fill="#facc15"/>', '<rect y="300" width="640" height="60" fill="#451a03"/>']
    return svg(640, 360, *p)


# ---------- Animated images: one round, so that it goes on without a jump ----------
def spinning_wheel(t):   # a round takes 3 seconds
    a = t / 3 * 360
    p = [f'<path d="M150 170L92 346M150 170L208 346M70 346H230" stroke="#7c2d12" stroke-width="12" stroke-linecap="round"/>', '<circle cx="150" cy="150" r="118" fill="#fef3c7" stroke="#b45309" stroke-width="12"/>']
    p += [f'<path d="M150 150V32" stroke="#b45309" stroke-width="7" transform="rotate({a + k * 60:.1f} 150 150)"/>' for k in range(6)]
    for k, col in enumerate(("#dc2626", "#2563eb", "#16a34a", "#9333ea", "#0891b2", "#ea580c")):
        b = math.radians(a + k * 60 + 30)
        p.append(ball(150 + 88 * math.sin(b), 150 - 88 * math.cos(b), 17, col, b))
    return svg(300, 360, *p, '<circle cx="150" cy="150" r="15" fill="#7c2d12"/>')


def hot_chocolate(t):   # the steam goes up and comes back in 2 seconds
    p = []
    for k, x in enumerate((112, 150, 188)):
        a = t / 2 * 2 * math.pi + k * 1.9
        d = 13 * math.sin(a)
        p.append(f'<path d="M{x} 150C{x + 18 + d:.1f} 124 {x - 18 - d:.1f} 96 {x + d * 0.6:.1f} 66" fill="none" stroke="#94a3b8" stroke-width="9" stroke-linecap="round" opacity="{0.65 + 0.3 * math.cos(a):.2f}"/>')
    p += ['<path d="M226 196h26a34 34 0 0 1 0 74h-34" fill="none" stroke="#b91c1c" stroke-width="16"/>', '<path d="M62 172h176l-16 132q-3 16-20 16h-104q-17 0-20-16z" fill="#dc2626" stroke="#7f1d1d" stroke-width="4"/>', '<ellipse cx="150" cy="172" rx="88" ry="20" fill="#5b2c0d" stroke="#7f1d1d" stroke-width="4"/>',
          '<ellipse cx="128" cy="170" rx="17" ry="9" fill="#fff7ed"/>', '<ellipse cx="166" cy="174" rx="19" ry="9" fill="#fff7ed"/>', '<path d="M40 332h220" stroke="#78350f" stroke-width="12" stroke-linecap="round"/>']
    return svg(300, 360, *p)


SPEAKER = svg(100, 100, '<rect x="3" y="3" width="94" height="94" rx="16" fill="#e5e7eb" stroke="#4b5563" stroke-width="4"/>', '<path d="M20 40h15l20-18v56l-20-18h-15z" fill="#374151"/>', '<path d="M65 38q9 12 0 24M74 28q17 22 0 44" fill="none" stroke="#374151" stroke-width="6" stroke-linecap="round"/>')
VIDEOS = {"marble-run": (marble_run, 6), "wind-turbine": (wind_turbine, 5), "puppet-show": (puppet_show, 5)}
GIFS = {"spinning-wheel": (spinning_wheel, 3), "hot-chocolate": (hot_chocolate, 2)}


# ---------- Sounds ----------
def tone(freq, length, decay, parts=(1, 0.3)):
    t = np.arange(int(RATE * length)) / RATE
    return sum(a * np.sin(2 * np.pi * freq * (k + 1) * t) for k, a in enumerate(parts)) * np.exp(-t * decay)


def finish_bell():
    t = np.arange(int(RATE * 2)) / RATE
    return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in ((880, 0.4, 2.2), (1760 * 1.19, 0.2, 3.2), (880 * 2.76, 0.16, 5), (880 * 5.4, 0.06, 9))) * np.minimum(1, t * 400)


def train_whistle():
    out = np.zeros(int(RATE * 2.4))
    for start, length in ((0.05, 0.5), (0.8, 1.4)):
        t = np.arange(int(RATE * length)) / RATE
        shape = np.minimum(1, np.minimum(t * 14, (length - t) * 8))
        one = sum(np.sin(2 * np.pi * f * t + 0.15 * np.sin(2 * np.pi * 5 * t)) for f in (466, 554, 698)) * 0.16 * shape
        out[int(RATE * start):int(RATE * start) + len(one)] += one
    return out


def drum_beat():
    out = np.zeros(int(RATE * 3.2))
    noise = np.random.default_rng(3).uniform(-1, 1, RATE)
    for k in range(8):
        at = int(RATE * 0.4 * k)
        t = np.arange(int(RATE * 0.35)) / RATE
        one = 0.8 * np.sin(2 * np.pi * (52 * t + 2.4 * (1 - np.exp(-t * 30)))) * np.exp(-t * 14) if k % 2 == 0 else 0.35 * noise[:len(t)] * np.exp(-t * 26)
        out[at:at + len(one)] += one[:len(out) - at]
    return out


SOUNDS = {"finish-bell": finish_bell, "train-whistle": train_whistle, "drum-beat": drum_beat}


def main():
    from playwright.sync_api import sync_playwright

    from make_html2_media import write_wav
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "speaker.svg").write_text(SPEAKER + "\n", encoding="utf-8")
    run = lambda *a: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *map(str, a)], check=True)   # noqa: E731
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
        tmp = Path(tmp)
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for name, (fn, seconds) in {**VIDEOS, **GIFS}.items():
            (OUT / f"{name}.svg").write_text(fn(0) + "\n", encoding="utf-8")
            gif = name in GIFS
            fps = 10 if gif else FPS
            pg = b.new_page(viewport={"width": 300, "height": 360} if gif else {"width": 640, "height": 360})
            pg.set_content('<body style="margin:0;overflow:hidden;background:#fff"></body>')
            for k in range(seconds * fps):
                pg.evaluate("h => { document.body.innerHTML = h }", fn(k / fps))
                pg.screenshot(path=str(tmp / f"{name}-{k:03d}.png"))
            pg.close()
            if gif:
                run("-framerate", fps, "-i", tmp / f"{name}-%03d.png", "-vf", "split[a][b];[a]palettegen=max_colors=48[p];[b][p]paletteuse=dither=none", "-loop", 0, OUT / f"{name}.gif")
            else:
                run("-framerate", fps, "-i", tmp / f"{name}-%03d.png", "-c:v", "libx264", "-preset", "slow", "-crf", 26, "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an", OUT / f"{name}.mp4")
        b.close()
        for name, fn in SOUNDS.items():
            write_wav(tmp / f"{name}.wav", fn())
            run("-i", tmp / f"{name}.wav", "-c:a", "libmp3lame", "-b:a", "96k", OUT / f"{name}.mp3")
    for f in ("marble-run.mp4", "finish-bell.mp3", "spinning-wheel.gif"):
        shutil.copy(OUT / f, FILES / f)
    for f in sorted(OUT.iterdir()):
        print(f"{f.name}: {f.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
