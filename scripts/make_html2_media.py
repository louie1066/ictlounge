#!/usr/bin/env python3
"""Sample sound and video for HTML and CSS Advanced (Section 6, Sound, Video and Embeds), made here so there is no licence to check.

Writes to images/html-course-2/:
  chime.mp3        a 2-second three-note chime (C, E, G), for <audio>
  ball.mp4         a 4-second video of an orange ball bouncing on grass, with a soft "tock" at each bounce (H.264 + AAC), for <video>
  ball-poster.png  the first frame of the video, for poster="..."
  ball.vtt         captions for the video, for <track>
The editor (js/html-course.js, SAMPLE_MEDIA) loads them by their short name or inside images/, like the Course 1 sample pictures.
Needs numpy, cairocffi and ffmpeg.  Run:  python3 scripts/make_html2_media.py
"""
import subprocess
import tempfile
import wave
from pathlib import Path

import cairocffi as cairo
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "images" / "html-course-2"
RATE = 44100
W, H, FPS, SECONDS = 640, 360, 24, 4
GROUND = 300          # y of the grass line
R = 34                # ball radius
BOUNCES = [(0.0, 1.3, 230), (1.3, 2.4, 140), (2.4, 3.2, 70), (3.2, 3.7, 25)]   # (start, end, height in px) of each hop


def write_wav(path, samples):
    data = (np.clip(samples, -1, 1) * 32000).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(data.tobytes())


def tone(freq, length, decay):
    t = np.arange(int(RATE * length)) / RATE
    return (np.sin(2 * np.pi * freq * t) + 0.3 * np.sin(4 * np.pi * freq * t)) * np.exp(-t * decay)


def chime():
    total = np.zeros(int(RATE * 2.0))
    for k, f in enumerate((523.25, 659.25, 783.99)):   # C5, E5, G5
        start = int(RATE * 0.25 * k)
        note = tone(f, 2.0 - 0.25 * k, 3.0) * 0.35
        total[start:start + len(note)] += note
    return total


def ball_y(t):
    """Height of the ball's bottom above the grass at time t (a parabola for each hop)."""
    if t < BOUNCES[0][0]:
        return 0
    for start, end, height in BOUNCES:
        if start <= t < end:
            x = (t - start) / (end - start)
            return 4 * height * x * (1 - x) if start > 0 else height * (1 - x * x)   # the first hop starts at the top
    return 0


def ball_x(t):
    return 120 + min(t, 3.7) * 100


def draw(t):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(surf)
    sky = cairo.LinearGradient(0, 0, 0, GROUND)
    sky.add_color_stop_rgb(0, 0.53, 0.78, 0.97)
    sky.add_color_stop_rgb(1, 0.86, 0.94, 1.0)
    c.set_source(sky)
    c.paint()
    c.set_source_rgb(0.30, 0.66, 0.29)
    c.rectangle(0, GROUND, W, H - GROUND)
    c.fill()
    x, y = ball_x(t), GROUND - R - ball_y(t)
    c.set_source_rgba(0, 0, 0, 0.18)   # shadow on the grass, smaller when the ball is high
    c.save()
    c.translate(x, GROUND + 4)
    c.scale(1, 0.25)
    c.arc(0, 0, R * (1 - min(0.6, ball_y(t) / 400)), 0, 2 * np.pi)
    c.restore()
    c.fill()
    grad = cairo.RadialGradient(x - 10, y - 12, 4, x, y, R)
    grad.add_color_stop_rgb(0, 1.0, 0.80, 0.45)
    grad.add_color_stop_rgb(1, 0.93, 0.45, 0.05)
    c.set_source(grad)
    c.arc(x, y, R, 0, 2 * np.pi)
    c.fill()
    c.set_source_rgb(0.55, 0.25, 0.02)
    c.set_line_width(3)
    c.arc(x, y, R, 0, 2 * np.pi)
    c.stroke()
    surf.flush()
    return surf


def frame(t):
    surf = draw(t)
    buf = np.frombuffer(surf.get_data(), np.uint8).reshape(H, surf.get_stride() // 4, 4)[:, :W, :3]
    return buf[:, :, ::-1].copy()   # BGRX -> RGB


def bounce_sound():
    total = np.zeros(int(RATE * SECONDS))
    for k, (start, end, height) in enumerate(BOUNCES):
        hit = int(RATE * end)
        tock = tone(180, 0.25, 30) * (0.5 * height / 230 + 0.1)
        total[hit:hit + len(tock)] += tock[:len(total) - hit]
    return total


VTT = """WEBVTT

00:00:00.000 --> 00:00:01.300
An orange ball falls onto the grass.

00:00:01.300 --> 00:00:02.400
[tock] It bounces back up.

00:00:02.400 --> 00:00:04.000
Each bounce is smaller, until the ball stops.
"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        write_wav(tmp / "chime.wav", chime())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp / "chime.wav"), "-codec:a", "libmp3lame", "-b:a", "96k",
                        str(OUT / "chime.mp3")], check=True)
        write_wav(tmp / "tock.wav", bounce_sound())
        frames = [frame(i / FPS) for i in range(FPS * SECONDS)]
        enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                                "-i", "-", "-i", str(tmp / "tock.wav"), "-c:v", "libx264", "-preset", "veryfast", "-crf", "26",
                                "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-c:a", "aac", "-b:a", "64k", "-shortest",
                                str(OUT / "ball.mp4")], stdin=subprocess.PIPE)
        for f in frames:
            enc.stdin.write(f.tobytes())
        enc.stdin.close()
        if enc.wait():
            raise SystemExit("ffmpeg could not make ball.mp4")
        draw(0).write_to_png(str(OUT / "ball-poster.png"))   # poster: the first frame
    (OUT / "ball.vtt").write_text(VTT, encoding="utf-8")
    for name in ("chime.mp3", "ball.mp4", "ball-poster.png", "ball.vtt"):
        print(f"{name}: {(OUT / name).stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
