"""Draws the Analogue and Digital Data lesson's own pictures (no brand names, logos or third-party art).
Reuses the small device drawings in the other scripts. Run: python3 scripts/analogue_digital_diagrams.py"""
import base64, io
from math import sin, pi
from PIL import Image
from computer_hardware_diagram import R, C, P, rep, monitor, speakers, sound
from computer_components_diagrams import mid
from software_examples import T, B, G, OUT, FONT, INK, headphones

BLUE, YELLOW = "#bae6fd", "#fef3a8"   # boxes light blue, arrows light yellow with a black outline
def save(name, w, h, body):
    (OUT / f"analogue-digital-{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT}>\n{B(0, 0, w, h, "#ffffff")}\n{body}\n</svg>\n', encoding="utf-8")
def wave(x, y, w, amp, n, col="#1d4ed8", sw=6):   # smooth sound wave: n full waves, starting at x, y
    pts = [(x + w*i/(n*24), y - amp*sin(2*pi*i/24)) for i in range(n*24 + 1)]
    return P("M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts), s=col, sw=sw)
def bits(x, y, text, size=40, col="#1d4ed8", anchor="middle"):
    return f'<text x="{x}" y="{y}" font-family="Consolas, Menlo, \'Courier New\', monospace" font-size="{size}" font-weight="bold" fill="{col}" text-anchor="{anchor}" textLength="{len(text)*size*.56:.0f}" lengthAdjust="spacingAndGlyphs">{text}</text>'
def block(x, y, w=80, h=52, turn=0):   # block arrow centred on x, y
    a = w/2; t = h*.22; n = a - 34
    return f'<g transform="translate({x} {y}) rotate({turn})">{P(f"M{-a} {-t} H{n} V{-h/2} L{a} 0 L{n} {h/2} V{t} H{-a} Z", YELLOW, "#111827", 3)}</g>'
def box(x, y, w, h, text, size=44):
    return R(x - w/2, y - h/2, w, h, BLUE, 12, "#111827", 3) + mid(x, y + size*.36, text, size, "#111827", True)
def mic():      # hand-held microphone, centred on 0,0
    return f'<g transform="rotate(32)">{P("M-15 -14 L-9 66 Q0 74 9 66 L15 -14 Z", "#374151", INK, 2)}{C(0, -34, 26, "#9ca3af", INK, 2)}{P("M-22 -46 H22 M-26 -34 H26 M-22 -22 H22 M-12 -57 V-11 M0 -60 V-8 M12 -57 V-11", s="#4b5563", sw=2)}{R(-20, -16, 40, 10, "#1f2933", 3)}</g>'
def player():   # small music player
    return R(-46, -74, 92, 148, "#1f2933", 14, INK, 2) + R(-36, -62, 72, 56, "#bae6fd", 4) + P("M-8 -22 V-50 L14 -56 V-28", s="#1d4ed8", sw=5) + C(-15, -21, 8, "#1d4ed8", "none", 0) + C(7, -27, 8, "#1d4ed8", "none", 0) + C(0, 34, 26, "#e5e7eb", INK, 2) + P("M-6 22 L12 34 L-6 46 Z", INK, "none", 0)
def note(x, y, col="#7c3aed", s=1):
    return G(x, y, s, P("M0 0 V-40 L26 -46 V-6", s=col, sw=6) + C(-8, 1, 9, col, "none", 0) + C(18, -5, 9, col, "none", 0))
def person(col="#0f766e", cans=False):   # head and shoulders
    hair = P("M-46 -4 C-54 -68 54 -68 46 -4 C40 -30 -30 -34 -46 -4 Z", "#5b3a1e", "none", 0)
    face = C(0, 0, 44, "#e0ac7e", INK, 2) + hair + C(-15, 2, 4.5, INK, "none", 0) + C(15, 2, 4.5, INK, "none", 0) + P("M-14 19 Q0 31 14 19", s=INK, sw=4)
    top = P("M-78 118 C-78 62 -40 54 0 54 C40 54 78 62 78 118 Z", col, INK, 2) + R(-13, 38, 26, 24, "#e0ac7e", 6, "none", 0)
    band = P("M-47 2 C-52 -72 52 -72 47 2", s="#374151", sw=9) + R(-58, -14, 20, 38, "#1f2933", 8) + R(38, -14, 20, 38, "#1f2933", 8)
    return top + face + (band if cans else "")

def E(x, y, rx, ry, fill, s=INK, sw=2): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{s}" stroke-width="{sw}"/>'
BAD = "#dc2626"

# ---------- 1. Everything digital is stored as binary ----------
def binary():
    body = B(0, 0, 800, 600, "#0b1220", 14)
    pic = "".join(B(-46 + c*23, -46 + r*23, 22, 22, "#ef4444" if (r, c) == (1, 1) else ("#38bdf8", "#facc15", "#22c55e")[(r*2 + c) % 3]) for r in range(4) for c in range(4))
    for i, (name, art, note_text, code) in enumerate((("Text", mid(0, 26, "Hi", 74, "#1d4ed8", True), "The letters H and i", "0100100001101001"),
                                                      ("Picture", pic, "Part of the code for one square", "1110111101000100"),
                                                      ("Sound", wave(-52, 0, 104, 30, 2), "One tiny slice of the sound", "1011001000101101"))):
        y = 20 + i*190
        body += B(20, y, 760, 180, "#1e293b", 12) + R(36, y + 16, 148, 148, "#ffffff", 10, "#94a3b8", 3) + G(110, y + 90, 1.1, art)
        body += T(210, y + 52, name, 38, "#ffffff", True) + T(210, y + 92, note_text, 31, "#e2e8f0") + bits(210, y + 148, code, 56, "#4ade80", "start")
    save("binary", 800, 600, body)

# ---------- 2. Sound waves reaching an ear ----------
def ear():
    skin, dark = "#e0ac7e", "#4a2c17"
    # listener, with 0,0 in the middle of the face; the ear nearest the speaker is easy to see
    one_ear = lambda f: f'<g transform="scale({f} 1)">' + P("M84 -26 C112 -52 134 -26 126 4 C120 28 104 46 84 34 Z", skin, INK, 5) + P("M94 -18 C108 -28 118 -14 112 2 C108 14 100 16 98 24", s="#8a5a33", sw=5) + "</g>"
    man = P("M-150 230 C-150 150 -96 126 -36 116 H36 C96 126 150 150 150 230 Z", "#0f766e", INK, 5) + P("M-30 76 H30 V118 Q0 142 -30 118 Z", "#cf9566", INK, 4) + one_ear(-1) + one_ear(1)
    man += P("M-86 -10 C-88 70 -46 100 0 100 C46 100 88 70 86 -10 C84 -80 -84 -80 -86 -10 Z", skin, INK, 5) + P("M-90 -14 C-100 -96 -50 -118 6 -112 C64 -114 100 -84 88 -8 C70 -16 62 -34 56 -50 C26 -36 -30 -38 -56 -48 C-60 -32 -70 -16 -88 -8 Z", dark, INK, 5)
    man += "".join(C(x, 4, 9, INK, "none", 0) + C(x + 3, 1, 3, "#ffffff", "none", 0) + P(f"M{x - 15} -20 Q{x} -30 {x + 15} -20", s=dark, sw=7) for x in (-34, 34)) + P("M0 8 Q12 28 -2 32", s="#a8683f", sw=5) + P("M-28 50 Q0 86 28 50 Z", "#ffffff", INK, 4)
    speaker = R(-62, -120, 124, 240, "#334155", 14, INK, 5) + "".join(C(0, y, r, "#64748b", INK, 4) + C(0, y, r*.62, "#94a3b8", INK, 3) + C(0, y, r*.26, "#1f2933", "none", 0) for y, r in ((-68, 28), (36, 48)))
    # one smooth line whose height changes: loud in the middle, quiet at the start and end
    pts = [(188 + i, 270 - (26 + 74*sin(pi*i/300)**2)*sin(2*pi*i/60)) for i in range(301)]
    line = P("M" + " L".join(f"{a} {b:.1f}" for a, b in pts), s="#1d4ed8", sw=9)
    b = B(0, 0, 800, 600, "#e0f2fe") + mid(400, 66, "Sound is analogue", 50, INK, True) + B(0, 446, 800, 154, "#ffffff") + P("M0 446 H800", s=INK, sw=4)
    b += G(98, 262, 1, speaker) + line + '<clipPath id="s"><rect width="800" height="444"/></clipPath><g clip-path="url(#s)">' + G(650, 256, .94, man) + "</g>" + P("M0 446 H800", s=INK, sw=4)
    b += mid(98, 424, "Speaker", 34, INK, True) + mid(338, 146, "Loud", 34, "#1d4ed8", True) + mid(476, 352, "Quiet", 34, "#1d4ed8", True) + mid(504, 146, "Ear", 34, INK, True) + P("M514 158 L540 214", s=INK, sw=4) + C(540, 214, 6, INK, "none", 0)
    b += mid(400, 508, "The sound wave changes smoothly.", 40, INK, True) + mid(400, 562, "There are no jumps or gaps in the line.", 38)
    save("sound-to-ear-2", 800, 600, b)

# ---------- 3. A digital clock jumps from one minute to the next ----------
SEG = {"0": "abcdef", "1": "bc", "2": "abged", ":": ""}
def seven(ch, x, y, on="#111827", off="#c3d3bd"):   # one seven-segment number, 60 wide and 110 high
    s = {"a": (8, 0, 44, 0), "b": (56, 6, 0, 42), "c": (56, 60, 0, 42), "d": (8, 108, 44, 0), "e": (4, 60, 0, 42), "f": (4, 6, 0, 42), "g": (8, 54, 44, 0)}
    order = sorted(s, key=lambda k: k in SEG[ch])
    return "".join(P(f"M{x + a} {y + b} l{c} {d}", s=on if k in SEG[ch] else off, sw=11) for k in order for a, b, c, d in [s[k]])
def clock_face(x, text):
    body = R(x, 40, 400, 240, "#1f2933", 26, INK, 3) + R(x + 28, 68, 344, 184, "#d6e4d0", 8, "#111827", 3)
    for ch, dx in zip(text.replace(":", ""), (46, 116, 220, 290)): body += seven(ch, x + dx, 105)
    return body + C(x + 200, 140, 8, "#111827", "none", 0) + C(x + 200, 182, 8, "#111827", "none", 0) + R(x + 50, 278, 50, 18, "#1f2933", 4) + R(x + 300, 278, 50, 18, "#1f2933", 4)
def clock_jump():
    arrow = block(500, 160, 116, 76)
    save("clock-jump", 1000, 400, clock_face(16, "12:00") + clock_face(584, "12:01") + arrow + mid(500, 92, "Jump!", 36, INK, True) + mid(500, 360, "The clock never shows a time between 12:00 and 12:01.", 36, INK, True))

# ---------- 4. Typed text ----------
def typed_text():
    c = "#1d5f8a"
    body = B(12, 12, 776, 576, "#cbd5e1", 14) + R(12, 12, 776, 74, c, 14, "none", 0) + B(12, 60, 776, 26, c) + T(40, 62, "Word processor", 36, "#ffffff", True) + B(12, 86, 776, 72, "#e2e8f0")
    body += T(44, 136, "B", 38, INK, True) + f'<text x="104" y="136" font-size="38" font-style="italic" fill="{INK}">I</text><text x="146" y="136" font-size="38" text-decoration="underline" fill="{INK}">U</text>' + "".join(P(f"M{230 + g*90} {108 + i*14} H{288 + g*90 - (i % 2)*16}", s=INK, sw=5) for g in range(3) for i in range(3))
    body += B(90, 186, 620, 402, "#ffffff") + T(132, 276, "This is digital text", 50, INK) + P("M532 232 V286", s=c, sw=5)
    body += T(132, 366, "The computer stores", 34, "#475569") + T(132, 410, "the letter T as:", 34, "#475569") + bits(132, 490, "01010100", 66, c, "start")
    save("typed-text", 800, 600, body + R(12, 12, 776, 576, "none", 14, c, 5))

# ---------- 5. Conversion diagrams ----------
def label(x, y, *lines, size=34):
    return "".join(mid(x, y + i*(size + 6), t, size, INK, True) for i, t in enumerate(lines))
def adc():
    save("adc", 1000, 300, wave(20, 120, 220, 60, 3) + block(306, 120, 96, 60) + box(500, 120, 200, 130, "ADC", 58) + block(694, 120, 96, 60) + bits(872, 138, "10010011", 52) + label(142, 252, "Analogue signal") + label(872, 252, "Digital data") + label(500, 252, "Converter"))
def dac():
    save("dac", 1000, 300, bits(128, 138, "10010011", 52) + block(306, 120, 96, 60) + box(500, 120, 200, 130, "DAC", 58) + block(694, 120, 96, 60) + wave(760, 120, 220, 60, 3) + label(128, 252, "Digital data") + label(858, 252, "Analogue signal") + label(500, 252, "Converter"))
def mic_adc():
    body = G(104, 170, 1.3, mic()) + wave(182, 116, 130, 34, 2) + block(247, 206, 130, 56) + box(430, 170, 190, 130, "ADC", 56) + bits(630, 134, "0101101", 44) + block(630, 206, 130, 56) + G(850, 170, 1.45, monitor())
    save("microphone-adc", 1000, 350, body + label(108, 320, "Microphone") + label(247, 62, "Analogue") + label(630, 62, "Digital") + label(850, 320, "Computer"))
def dac_out():
    body = G(140, 170, 1.45, monitor()) + bits(350, 134, "0101101", 44) + block(350, 206, 130, 56) + box(550, 170, 190, 130, "DAC", 56) + wave(670, 116, 130, 34, 2) + block(735, 206, 130, 56) + G(894, 170, 1.4, headphones())
    save("dac-headphones", 1000, 350, body + label(140, 320, "Computer") + label(350, 62, "Digital") + label(735, 62, "Analogue") + label(886, 320, "Headphones"))

# ---------- 6. A digital music player ----------
def music_player_steps():
    body = B(10, 10, 300, 440, "#dbe7f7", 16) + B(350, 10, 300, 440, "#fde68a", 16) + B(690, 10, 300, 440, "#cde8c4", 16)
    body += G(160, 118, 1.2, player()) + bits(160, 270, "10010011", 48) + label(160, 334, "1. The music file", "is stored as", "digital data")
    body += box(500, 118, 190, 130, "DAC", 56) + wave(410, 252, 180, 26, 3) + label(500, 334, "2. The DAC in the", "player makes an", "analogue signal")
    body += G(840, 118, 1.15, person("#7c3aed", True)) + note(736, 98) + note(934, 98, "#be123c") + label(840, 334, "3. Headphones", "turn the signal", "into sound waves")
    save("music-player", 1000, 460, body + "".join(P(f"M{x} 204 L{x + 32} 230 L{x} 256 Z", INK, "#ffffff", 4) for x in (314, 654)))


def music_player():   # same layout as Mark's original slide: 1s and 0s on the player, a listener, and the wave she hears
    skin, hair, cup = "#c98d5e", "#1f2937", "#0d9488"
    limb = lambda d, w=34: P(d, s=INK, sw=w + 10) + P(d, s=skin, sw=w)
    # listener, with 0,0 in the middle of her face
    girl = P("M-98 -10 C-104 -128 104 -128 98 -10 C104 60 132 110 104 158 C60 186 -60 186 -104 158 C-132 110 -104 60 -98 -10 Z", hair, INK, 5)
    girl += limb("M96 190 L166 176 L132 74") + P("M-140 300 C-144 170 -92 136 -34 122 H34 C92 136 144 170 140 300 Z", "#f59e0b", INK, 5) + P("M-30 80 H30 V122 Q0 150 -30 122 Z", "#b57a4c", INK, 4)
    girl += P("M84 150 C122 158 142 176 150 204 L98 218 Z", "#f59e0b", INK, 5) + P("M8 196 l10 21 23 3 -17 16 4 23 -20 -11 -20 11 4 -23 -17 -16 23 -3 Z", "#fef3c7", INK, 3)
    girl += P("M-84 -6 C-86 70 -46 98 0 98 C46 98 86 70 84 -6 C80 -84 -80 -84 -84 -6 Z", skin, INK, 5) + P("M-88 -4 C-96 -92 -40 -106 8 -102 C60 -104 96 -84 88 -4 C80 -34 58 -52 30 -62 C2 -34 -58 -30 -88 -4 Z", hair, INK, 4)
    girl += P("M-54 6 Q-36 -18 -18 6 M18 6 Q36 -18 54 6", s=INK, sw=7) + "".join(E(x, 32, 14, 9, "#e8795f", "none", 0) for x in (-52, 52)) + P("M0 14 Q9 26 -2 30", s="#94572f", sw=5) + P("M-32 44 Q0 92 32 44 Z", "#ffffff", INK, 4)
    girl += P("M-100 -4 C-112 -146 112 -146 100 -4", s=INK, sw=24) + P("M-100 -4 C-112 -146 112 -146 100 -4", s=cup, sw=14) + "".join(E(x, 12, 25, 40, cup, INK, 5) + E(x*1.06, 12, 10, 22, "#99f6e4", "none", 0) for x in (-102, 102))
    girl += "".join(P(f"M112 {y} H138", s=INK, sw=20) + P(f"M112 {y} H138", s=skin, sw=12) for y in (32, 48, 64))   # fingers on the headphones
    girl += P("M-100 52 C-124 120 -20 130 -66 178", s=INK, sw=12) + P("M-100 52 C-124 120 -20 130 -66 178", s="#5eead4", sw=6) + limb("M-116 226 L-126 286 L-84 262", 30) + P("M-138 236 C-140 190 -124 162 -100 154 L-84 232 Z", "#f59e0b", INK, 5)
    girl += G(-66, 236, .78, player()) + "".join(P(f"M-108 {y} H-90", s=INK, sw=19) + P(f"M-108 {y} H-90", s=skin, sw=11) for y in (232, 248, 264))
    pts = [(690 + i, 330 - (6 + 74*sin(pi*i/290)**2)*sin(2*pi*i/29)) for i in range(0, 291)]
    line = P("M" + " L".join(f"{a} {b:.1f}" for a, b in pts), s="#1d4ed8", sw=8)
    key = lambda x, y, t, w: mid(x, y, t, 37, "#1d4ed8", True) + P(f"M{x - w/2} {y + 9} H{x + w/2}", s="#1d4ed8", sw=4)
    b = B(0, 0, 1000, 570, "#eff6ff") + '<clipPath id="m"><rect width="1000" height="486"/></clipPath><g clip-path="url(#m)">' + G(478, 190, 1, girl) + "</g>"
    b += R(20, 40, 250, 230, "#ffffff", 8, INK, 5) + "".join(bits(145, 97 + i*50, t, 46, INK) for i, t in enumerate(("1001 0011", "0010 1110", "1010 0101", "0001 0011")))
    b += mid(145, 322, "The data on the", 35) + mid(145, 366, "MP3 player is", 35) + key(145, 412, "digital data", 206)
    b += P("M272 250 L376 398", s=BAD, sw=5) + C(376, 398, 7, BAD, "none", 0) + P("M690 128 L610 188", s=BAD, sw=5) + C(610, 188, 7, BAD, "none", 0)
    b += mid(838, 82, "The music in her", 35) + mid(838, 126, "ears is an", 35) + key(838, 172, "analogue", 160) + key(838, 220, "sound wave", 196) + line
    b += note(306, 90, "#7c3aed", 1.1) + note(306, 184, "#db2777", .9) + note(640, 66, "#db2777", .9) + note(612, 122, "#7c3aed", .8)
    b += B(0, 486, 1000, 84, "#1d5f8a") + mid(500, 541, "The DAC in the player changes digital to analogue.", 37, "#ffffff", True)
    save("music-player-2", 1000, 570, b)

# ---------- 7. A sound card does both jobs (laid out like Mark's original picture) ----------
def step(x, y, n, lines, w):   # cream label, centred on x, with its step number on the top left corner
    return R(x - w/2, y, w, 34 + len(lines)*40, "#fffbeb", 8, INK, 3) + "".join(mid(x, y + 45 + i*40, t, 33, INK, True) for i, t in enumerate(lines)) + C(x - w/2, y + 4, 27, "#facc15", INK, 3) + mid(x - w/2, y + 16, str(n), 34, INK, True)
def slope(x, y, w, amp, n, turn):   # a sound wave drawn at an angle
    return f'<g transform="translate({x} {y}) rotate({turn})">{wave(0, 0, w, amp, n, "#15803d", 5)}</g>'
def sound_card_steps():
    body = B(0, 0, 1400, 700, "#f1f5f9", 14)
    for x in (250, 1150): body += G(x, 238, 1.75, sound())
    body += G(700, 240, 1.75, monitor())
    for x in (384, 836): body += bits(x + 90, 212, "1001 0011", 30) + P(f"M{x} 240 H{x + 150}", s=INK, sw=9) + P(f"M{x + 146} 220 L{x + 180} 240 L{x + 146} 260 Z", INK, "none", 0)
    body += G(100, 510, 1.05, person()) + "".join(P(f"M{162 + i*16} {498 - i*7} q{10 + i*3} {20 + i*7} 0 {40 + i*14}", s="#1d4ed8", sw=5) for i in range(3)) + G(244, 544, 1.25, mic())
    body += slope(222, 458, 140, 20, 4, -72) + slope(1180, 318, 140, 20, 4, 48)
    body += G(1300, 536, 1.5, speakers()) + note(1304, 420) + note(1366, 408, "#be123c", .85)
    body += step(270, 36, 2, ("The ADC in the sound", "card makes digital data"), 440) + step(1125, 36, 4, ("The DAC in the sound card", "makes an analogue signal"), 490)
    body += step(700, 384, 3, ("The computer stores and", "edits the digital data"), 460)
    save("sound-card-both-jobs", 1400, 700, body + step(530, 560, 1, ("A microphone captures", "the sound waves"), 410) + step(990, 560, 5, ("The speakers turn", "the signal into sound"), 390))

# ---------- 8. Where the microphone and speakers plug in (real photo from content/image-library, credited on the image credits page) ----------
def sound_card_ports():
    im, buf = Image.open(OUT.parents[1] / "image-library/sound-card-2.jpg").convert("RGB"), io.BytesIO()
    im.resize((1040, round(1040*im.height/im.width)), Image.LANCZOS).save(buf, "JPEG", quality=80, progressive=True)
    body = B(0, 0, 1400, 720, "#ffffff", 14) + f'<image x="620" y="24" width="785" height="680" href="data:image/jpeg;base64,{base64.b64encode(buf.getvalue()).decode()}"/>'
    pink, green = (713, 257), (713, 323)   # the pink and green ports in the photo
    body += P(f"M34 318 C90 420 460 {pink[1]} {pink[0]} {pink[1]}", s="#be185d", sw=9) + P(f"M250 500 C420 500 480 {green[1]} {green[0]} {green[1]}", s="#15803d", sw=9) + G(100, 210, 2, mic()) + G(150, 520, 2, speakers())
    for (x, y), c in ((pink, "#be185d"), (green, "#15803d")): body += C(x, y, 11, c, "#ffffff", 3)
    save("sound-card-connections", 1400, 720, body + step(440, 36, 1, ("The microphone plugs", "into the ADC port"), 420) + step(490, 588, 2, ("The speakers plug", "into the DAC port"), 360))

if __name__ == "__main__":
    for draw in (binary, ear, clock_jump, typed_text, adc, dac, mic_adc, dac_out, music_player_steps, music_player, sound_card_steps, sound_card_ports): draw()
