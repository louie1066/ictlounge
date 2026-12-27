"""Draws the application software picture in Hardware and Software: what the user wants to do, and the software that does it.
Uses the shared drawings in unit_4_drawings.py. Run: python3 scripts/application_software_diagram.py"""
from unit_4_drawings import *
save = saver("hardware-and-software")
def database(): return P("M-40 -34 V34 C-40 54 40 54 40 34 V-34 Z", "#a78bfa", INK, 4) + P("M-40 -10 C-40 10 40 10 40 -10 M-40 14 C-40 34 40 34 40 14", s=INK, sw=4) + E(0, -34, 40, 15, "#ddd6fe", INK, 4)
def photo():   # a picture with a paintbrush across it
    pic = R(-50, -40, 92, 76, "#7dd3fc", 4, INK, 4) + C(-26, -18, 10, "#facc15", "none", 0) + P("M-48 34 L-16 -6 L6 18 L18 6 L40 34 Z", "#22c55e", INK, 3)
    return pic + P("M52 -48 L20 4", s=INK, sw=17) + P("M52 -48 L20 4", s="#f59e0b", sw=9) + P("M26 4 L14 -4 C4 8 6 18 -2 26 C14 28 26 18 26 4 Z", BAD, INK, 3)
ROWS = [("Write a letter", "Word processor", page, "#dbeafe"), ("Add up costs", "Spreadsheet", sheet, "#ccfbf1"), ("Find a record", "Database", database, "#ede9fe"), ("Give a talk", "Presentation software", slide, "#ffedd5"), ("Edit a photo", "Image editor", photo, "#fee2e2")]
def application():
    k = '<clipPath id="u"><circle cx="70" cy="66" r="54"/></clipPath>'
    b = B(0, 0, 800, 600, "#f8fafc") + C(70, 66, 54, "#fef3c7", "none", 0) + k + '<g clip-path="url(#u)">' + G(70, 62, .62, person("#0f766e")) + "</g>" + C(70, 66, 54, "none", INK, 5)
    b += T(138, 56, "The user", 36, INK, True) + T(138, 98, "wants to:", 36, INK, True) + mid(549, 80, "Application software", 42, "#1d5f8a", True)
    for i, (task, app, icon, col) in enumerate(ROWS):
        y = 136 + i*92
        b += R(16, y, 234, 80, "#ffffff", 14, "#64748b", 3) + mid(133, y + 52, task, 35, INK) + ar(258, y + 40, 306, y + 40, WIFI, 9, 22)
        b += R(314, y, 470, 80, col, 14, INK, 4) + G(362, y + 40, .66, icon()) + T(410, y + 52, app, 34, INK, True)
    save("application-software-2", 800, 600, b)
if __name__ == "__main__": application()
