"""Draws the four arrows for the Comparison of Storage Media lesson (our own artwork, no brand names or logos).
Uses the shared Unit 2 and Unit 3 drawings. Run: python3 scripts/comparison_diagrams.py"""
from unit_3_drawings import *
save = saver("compare")

def arrow(name, top, bottom, a, b2, dark, pale):   # from the least to the most: a pale top and a dark arrow head, with one example at each end
    grad = f'<defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{pale}"/><stop offset="1" stop-color="{dark}"/></linearGradient></defs>'
    save(name, 550, 800, grad + mid(275, 46, top, 42, INK, True) + a + P("M250 216 H300 L326 470 H376 L275 580 L174 470 H224 Z", "url(#a)", INK, 5) + b2 + mid(275, 778, bottom, 42, INK, True))
def coins(n): return "".join(E(0, 46 - i*13, 44, 14, "#facc15", "#a16207", 4) for i in range(n))
if __name__ == "__main__":
    arrow("capacity", "Smallest capacity", "Largest capacity", G(275, 132, 1.2, disc("CD", "700 MB", "#fecaca")), G(275, 664, 1.25, cassette()), "#1d4ed8", "#dbeafe")
    arrow("access-speed", "Slowest access speed", "Fastest access speed", G(275, 132, 1.3, cassette()), G(275, 664, 1.35, ssd()), "#15803d", "#dcfce7")
    arrow("portability", "Least portable", "Most portable", G(275, 132, 1.15, hdd()), G(275, 664, 1.4, stick()), "#7c3aed", "#ede9fe")
    arrow("cost", "Cheapest", "Most expensive", G(275, 118, 1.2, coins(1)), G(200, 664, 1.1, coins(7)) + G(300, 664, 1.1, coins(7)) + G(366, 684, .9, coins(5)), "#b91c1c", "#fee2e2")
