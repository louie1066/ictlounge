"""Draws the pictures for the Introduction to Storage Medium lesson (our own artwork, no brand names or logos).
Uses the shared Unit 2 and Unit 3 drawings. Run: python3 scripts/storage_media_diagrams.py"""
from unit_3_drawings import *
save = saver("media")

def cd_drive():              # which part is the medium and which part is the device
    save("cd-and-cd-drive", 800, 600, G(380, 290, 2.15, drive()) + lead(600, 80, 440, 160) + tag(610, 62, 360, ["*CD drive*: the", "storage device"], 40) + lead(150, 520, 400, 410) + tag(180, 536, 330, ["*CD*: the storage", "medium"], 40))
def two_types():
    row = lambda y, col, art, a, b2: B(16, y, 768, 272, col, 16) + G(184, y + 136, 2.0, art) + rich(568, y + 104, f"*{a}*", 42, "middle") + rich(570, y + 160, f"*{b2} storage*", 39, "middle") + rich(570, y + 210, "Volatile" if b2 == "Temporary" else "Non-volatile", 36, "middle")
    save("temporary-and-permanent", 800, 600, row(16, "#fef3c7", ram(), "RAM", "Temporary") + row(312, "#dcfce7", stick(), "Memory stick", "Permanent"))
def kinds(name, col, items):
    b, n = B(0, 0, 800, 600, col, 12), len(items); h = (600 - 14*(n + 1))/n
    for i, (art, s, ls) in enumerate(items):
        y = 14 + i*(h + 14); b += B(16, y, 768, h, "#ffffff", 14) + G(200, y + h/2, s, art) + "".join(T(380, y + h/2 + 14 + (j - (len(ls) - 1)/2)*48, t, 42, INK, True) for j, t in enumerate(ls))
    save(name, 800, 600, b)
def bits(name, word, codes):   # one row of bits for each letter
    n = len(codes)*8; w = 1160/n; b = R(6, 6, 1188, 548, "#ffffff", 10, "#0369a1", 5) + tag(424, 84, 780, [word], 40, "#fed7aa")
    for i, d in enumerate("".join(codes)):
        gap = 20*(i//8) - 10*(len(codes) - 1); ww = (1160 - 20*(len(codes) - 1))/n; x = 20 + i*ww + 20*(i//8)
        b += R(x, 230, ww, 108, "#cffafe", 0, INK, 4) + mid(x + ww/2, 302, d, 54 if n == 8 else 44, INK, True)
    if n == 8: b += tag(1070, 84, 180, ["1 bit"], 40, "#c7d2fe") + ar(1108, 122, 1108, 220, "#c2410c", 12, 30) + P("M92 390 V420 H1108 V390", s=INK, sw=6) + tag(600, 460, 420, ["1 byte (8 bits)"], 42, "#c7d2fe")
    else:
        for k, ch in enumerate("BC"): b += P(f"M{40 + k*590} 356 V384 H{570 + k*590} V356", s=INK, sw=6) + mid(305 + k*590, 432, f"{ch} = 1 byte (8 bits)", 38, INK, True)
        b += tag(600, 496, 560, ["2 letters = 2 bytes (16 bits)"], 38, "#c7d2fe")
    save(name, 1200, 560, b)
def disk_floppies():
    cols = ("#dc2626", "#facc15", "#2563eb", "#16a34a", "#f97316", "#374151")
    pile = "".join(R(506 + (i*37 % 23) - 10, 520 - i*23, 210, 21, cols[(i*5) % 6], 3, INK, 3) + R(560 + (i*37 % 23) - 10, 526 - i*23, 60, 9, "#ffffff", 0, "none", 0) for i in range(18)) + G(612, 78, 1.0, floppy("#2563eb"))
    b = G(190, 190, 2.6, hdd()) + mid(190, 380, "2TB hard disk", 38, INK, True) + pile + mid(606, 584, "Floppy disks (1.44MB)", 34, INK, True)
    save("hard-disk-and-floppies", 800, 600, b + block(398, 260, 120, 90, "#38bdf8") + tag(218, 484, 412, ["*One* of these holds more", "than *a million* of these"], 34))

if __name__ == "__main__":
    cd_drive(); two_types()
    kinds("magnetic-media", "#dbeafe", [(hdd(), 1.9, ["Hard disk drive"]), (cassette(), 1.7, ["Magnetic tape"])])
    kinds("optical-media", "#fce7f3", [(disc("CD", "700 MB", "#fecaca"), 1.45, ["CD"]), (disc("DVD", "4.7 GB", "#fef3c7"), 1.45, ["DVD"]), (disc("Blu-ray", "25 GB", "#bfdbfe"), 1.45, ["Blu-ray disc"])])
    kinds("solid-state-media", "#dcfce7", [(ssd(), 1.5, ["Solid-state drive", "(SSD)"]), (sdcard(), 1.35, ["Memory card"]), (stick(), 1.6, ["Memory stick", "(pen drive)"])])
    bits("one-byte", "*1 byte* of binary for the letter *A*", ["01000001"])
    bits("two-bytes", "*2 bytes* of binary for the letters *B* and *C*", ["01000010", "01000011"])
    disk_floppies()
