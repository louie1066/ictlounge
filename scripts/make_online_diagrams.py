"""Web address anatomy diagram. Run from project root: python3 -I scripts/make_online_diagrams.py"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape
OUT = Path(__file__).resolve().parent.parent / "images"
CW = 9.0  # approximate monospace character width at 15px
def t(x, y, s, size=13, anchor="middle", bold=False, fill="#333"):
    w = ' font-weight="bold"' if bold else ""
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="sans-serif" font-size="{size}" fill="{fill}"{w}>{escape(s)}</text>'
def addr(y, text, start, length, fill, stroke):
    x0 = 20 + 0.0
    hx = x0 + start * CW + 2
    p = [f'<rect x="{x0-8}" y="{y-24}" width="{len(text)*CW+16}" height="36" rx="8" fill="#f1f5f9" stroke="#94a3b8" stroke-width="2"/>',
         f'<rect x="{hx}" y="{y-20}" width="{length*CW}" height="28" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="2"/>',
         f'<text x="{x0}" y="{y}" font-family="monospace" font-size="15" fill="#0f172a" textLength="{len(text)*CW}" lengthAdjust="spacing" xml:space="preserve">{escape(text)}</text>']
    return p
def main():
    a = "https://www.mybank.com/login"
    b = "https://www.mybank.com.secure-login.net/login"
    p = [t(260, 26, "Which part of a web address tells you who owns it?", 16, bold=True),
         t(20, 62, "Real", 15, "start", True, "#1d6f3a")]
    p += addr(98, a, a.index("mybank.com"), len("mybank.com"), "#bbf7d0", "#1d6f3a")
    p += [t(20, 134, "The owner is the name just before the first single /", 13, "start")]
    p += [t(20, 186, "Fake", 15, "start", True, "#b91c1c")]
    p += addr(222, b, b.index("secure-login.net"), len("secure-login.net"), "#fecaca", "#b91c1c")
    p += [t(20, 258, "It starts with mybank.com, but the owner is secure-login.net", 13, "start"),
          t(20, 280, "Words before the owner can be anything the scammer likes.", 13, "start")]
    desc = ("Two web addresses. Real: https://www.mybank.com/login, where mybank.com, the name just before the first single slash, is highlighted green as the owner. "
            "Fake: https://www.mybank.com.secure-login.net/login, where secure-login.net is highlighted red as the real owner, even though the address starts with mybank.com. "
            "Words before the owner can be anything the scammer likes.")
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 300" role="img" aria-labelledby="wa-t wa-d">\n  <title id="wa-t">Which part of a web address shows the owner</title>\n  <desc id="wa-d">{escape(desc)}</desc>\n  <rect width="520" height="300" fill="#ffffff"/>\n  ' + "\n  ".join(p) + "\n</svg>\n")
    (OUT / "web-address-owner.svg").write_text(s, encoding="utf-8"); print("wrote")
if __name__ == "__main__": sys.exit(main())
