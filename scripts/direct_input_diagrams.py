"""Draws the Direct Input Devices lesson's pictures (our own artwork, no brand names or logos). The barcodes and QR codes are real and can be scanned, except in direct-input-qr-parts.svg, where the coloured labels cover some of the squares.
Needs: pip install segno python-barcode. Run: python3 scripts/direct_input_diagrams.py"""
import barcode
from unit_2_drawings import *
save = saver("direct-input")

def devices():
    items = [(cardreader(), 1.0, 130, 148, ["Magnetic stripe", "reader"], 130, 28, (212, 190), (386, 270)), (cardreader("pin"), .85, 410, 126, ["Chip and PIN reader"], 400, 28, (430, 202), (448, 246)), (contactless(), .9, 616, 134, ["Contactless card reader"], 706, 28, (586, 206), (556, 250)),
             (barcodegun(), .95, 900, 180, ["Barcode reader"], 890, 96, (776, 204), (618, 272)), (rfidreader(), .95, 868, 372, ["RFID reader"], 868, 478, (808, 362), (640, 330)), (qrphone(), .95, 726, 546, ["QR code scanner"], 726, 636, (660, 482), (596, 412)),
             (omr(), .95, 118, 300, ["Optical mark", "reader (OMR)"], 118, 396, (200, 302), (384, 310)), (ocrpen(), 1.0, 300, 540, ["Optical character", "reader (OCR)"], 300, 622, (344, 474), (412, 416))]
    save("devices", 1000, 660, spokes(items))
def contactless():
    return R(-44, -40, 76, 112, "#374151", 11, INK, 3) + R(-34, -30, 56, 34, "#bbf7d0", 3) + "".join(R(-33 + (i % 3)*19, 14 + (i//3)*17, 15, 12, "#e5e7eb", 2, INK, 1) for i in range(9)) + turn(-20, R(4, -78, 76, 48, "#1d4ed8", 6, INK, 3) + R(14, -66, 16, 13, "#fbbf24", 2), 40, -54) + "".join(P(f"M{-26 + k*4} {-52 - k*11} Q{-6} {-66 - k*13} {14 - k*2} {-56 - k*12}", s="#ea580c", sw=5) for k in range(3))
def modules(kind, text):
    c = barcode.get_barcode_class(kind)(text); return c.build()[0], getattr(c, "get_fullcode", lambda: text)()
def lines(bits, x, y, w, h):
    u = w/len(bits); out, i = "", 0
    while i < len(bits):
        j = i
        while j < len(bits) and bits[j] == bits[i]: j += 1
        if bits[i] == "1": out += B(round(x + i*u, 2), y, round((j - i)*u, 2), h, "#000000")
        i = j
    return out
def barcodes():
    bits, code = modules("ean13", "200012345678"); bits = bits.replace("G", "1")
    save("barcode", 800, 460, lines(bits, 60, 40, 680, 320) + mid(400, 430, "  ".join((code[0], code[1:7], code[7:])), 62, "#000000", True))
    t = "ComputeLounge lessons"; bits, _ = modules("code128", t)
    save("barcode-21", 800, 600, lines(bits, 50, 150, 700, 220) + mid(400, 432, t, 46, "#000000", True))
LONG = ("A QR code can hold far more data than a barcode. This one holds exactly one thousand characters. A barcode in a shop holds only a short number, called the product ID. The computer uses that number to find the name and the price of the product in a database. "
        "A QR code is different, because its squares go across and down, so it can hold whole sentences, web addresses, contact details, calendar dates and places on a map. The three large squares in the corners tell the scanner where the code is and which way up it is. "
        "The small square near the fourth corner helps the scanner to read the code from an angle. When a QR code holds more data, it does not have to get bigger. Its squares get smaller and there are more of them. That is why this code looks so busy next to a simple one. "
        "If you scan it with a phone, all of this text will appear on the screen. QR codes also have spare data built in, so they can often still be read when part of the code is dirty or torn. Now try to make a QR code of your own, and test it with a phone. Remember to check where a code goes before you open it.")
def codes():
    t = (LONG + " Codes from strangers can lead to fake websites, so take care and ask an adult if you are not sure.")[:1000]
    assert len(t) == 1000, len(t)
    for name, data in (("qr-1000", t), ("qr-calendar", "BEGIN:VEVENT\nSUMMARY:Computing club\nDTSTART:20270115T153000\nDTEND:20270115T163000\nEND:VEVENT"), ("qr-web", "https://computelounge.com"), ("qr-place", "geo:48.8584,2.2945")):
        save(name, 600, 600, qr(data, 600)[0])
def qr_parts():
    art, n, u = qr("https://computelounge.com/igcse-ict/", 420, 1, "m", 3); s = 7*u; m = u; e = 420 - m - s; al = 420 - m - 9*u
    fr = lambda x, y, w, c: f'<rect x="{x - 5:.1f}" y="{y - 5:.1f}" width="{w + 10:.1f}" height="{w + 10:.1f}" fill="none" stroke="{c}" stroke-width="10"/>'
    b = B(0, 0, 800, 600, "#ffffff") + f'<g transform="translate(20 90)">{art}{fr(m, m, s, "#c026d3")}{fr(e, m, s, "#c026d3")}{fr(m, e, s, "#c026d3")}{fr(al, al, 5*u, "#15803d")}</g>'
    lab = lambda y, c, a, ls: R(470, y, 316, 68 + 36*len(ls), "#ffffff", 12, c, 7) + T(488, y + 42, a, 33, c, True) + "".join(T(488, y + 80 + i*34, t, 28) for i, t in enumerate(ls))
    save("qr-squares", 800, 600, b + lab(70, "#a21caf", "Position squares", ["3 large squares"]) + lab(246, "#15803d", "Alignment square", ["1 small square"]) + lab(422, "#1f2937", "Squares", ["Black = 1, white = 0"]))
def epos():
    gun = G(170, 130, 1.5, turn(180, barcodegun(False))) if False else P("M60 60 C120 20 210 40 250 90 L330 150 L300 210 L200 170 C150 170 90 150 60 120 Z", "#e5e7eb", INK, 5) + P("M200 170 L300 210 L336 150 L352 164 L312 232 L192 190 Z", "#1f2933", INK, 4) + P("M204 196 L306 230 L330 300 L150 300 Z", "#fecaca", "none", 0)
    code = R(130, 290, 220, 96, "#ffffff", 4, INK, 3) + lines(modules("ean8", "2000014")[0].replace("G", "1"), 146, 300, 188, 58) + mid(240, 378, "787324", 22, INK, True)
    rows = [("Product ID", "Product name", "Price", "Quantity"), ("392870", "Bread (white)", "$2.99", "79"), ("343124", "Yogurt", "$1.89", "104"), ("787324", "Potatoes", "$4.99", "38")]; X = (640, 790, 990, 1086, 1190)
    table = "".join(B(X[c], 20 + r*48, X[c + 1] - X[c] - 2, 46, "#1f2933" if r == 0 else "#fde68a" if r == 3 else ("#e2e8f0", "#f1f5f9")[r % 2]) + T(X[c] + 9, 52 + r*48, v, 24 if r else 22, "#ffffff" if r == 0 else INK, r in (0, 3)) for r, row in enumerate(rows) for c, v in enumerate(row)) + R(638, 18, 552, 196, "none", 3, INK, 3)
    till = R(850, 310, 340, 300, "#374151", 12, INK, 4) + R(866, 326, 308, 170, "#ffffff", 4, INK, 3) + "".join(T(882, 362 + i*34, a, 25, INK, i == 3) + T(1160, 362 + i*34, p, 25, INK, i == 3, "end") for i, (a, p) in enumerate((("Bread (white)", "$2.99"), ("Yogurt", "$1.89"), ("Potatoes", "$4.99"), ("Total", "$9.87")))) + "".join(R(870 + (i % 6)*51, 510 + (i//6)*30, 44, 24, "#22c55e" if i in (5, 11) else "#e5e7eb", 4, INK, 1.5) for i in range(18))
    b = gun + code + table + till + block(500, 110, 170, 96) + block(1020, 262, 80, 96, a=90)
    b += step(30, 420, 380, 1, ["The barcode reader scans the", "barcode and inputs the data", "into a computer, which", "identifies the product ID."], 25)
    b += step(450, 236, 370, 2, ["The computer uses the", "product ID to find the name", "and price, and updates the", "quantity in the database."], 25)
    save("epos", 1200, 620, b + step(450, 430, 370, 3, ["The name and price are", "shown on the EPOS terminal", "and added to the", "customer's bill."], 25))
def rfid():
    tag = R(40, 330, 130, 110, "#fef3c7", 8, INK, 5) + f'<path d="M58 348 H152 V422 H58 V362 H138 V408 H72 V376 H124" fill="none" stroke="#c2410c" stroke-width="5"/>' + R(96, 384, 22, 18, "#1f2933", 2)
    wav = "".join(P(f"M{190 + k*34} {330 - k*22} Q{226 + k*40} {384 - k*6} {190 + k*34} {438 + k*12}", s="#1d4ed8", sw=8) for k in range(3))
    ant = P("M330 60 L392 90 V470 L330 440 Z", "#cbd5e1", INK, 5) + P("M344 92 L378 108 V438 L344 422 Z", "#f8fafc", INK, 4)
    rd = P("M392 200 C440 200 450 150 500 150", s=INK, sw=6) + R(500, 104, 170, 88, "#374151", 10, INK, 5) + C(530, 148, 9, "#22c55e") + C(560, 148, 9, "#facc15") + P("M670 150 C740 150 750 220 720 270", s=INK, sw=6)
    save("rfid", 800, 600, B(0, 0, 800, 600, "#f8fafc") + tag + wav + ant + rd + G(610, 390, 1.35, computer()) + mid(104, 486, "RFID tag", 34, INK, True) + mid(210, 240, "Radio", 32, "#1d4ed8", True) + mid(210, 276, "waves", 32, "#1d4ed8", True) + mid(362, 524, "Antenna", 34, INK, True) + mid(362, 560, "(aerial)", 32) + mid(586, 80, "RFID reader", 34, INK, True) + mid(610, 548, "Computer", 34, INK, True))
def ocr_software():
    body = R(10, 10, 780, 580, "#e2e8f0", 14, INK, 5) + B(13, 13, 774, 58, "#1d4ed8", 11) + T(34, 54, "OCR software", 34, "#ffffff", True)
    txt = ("The first", "computers filled", "a whole room.", "Now one fits", "in your pocket.")
    serif = "".join(f'<text x="62" y="{190 + i*54}" font-family="Georgia, Times, serif" font-size="38" fill="#44403c">{t}</text>' for i, t in enumerate(txt))
    left = R(36, 92, 340, 370, "#ffffff", 4, INK, 3) + turn(-3, B(52, 120, 308, 316, "#f5ecd7") + serif, 206, 280)
    right = R(424, 92, 340, 370, "#ffffff", 4, "#1d4ed8", 6) + "".join(T(446, 186 + i*54, t, 37) for i, t in enumerate(txt)) + B(442, 260 - 0, 0, 0, "#fff") + P("M694 372 V408", s="#1d4ed8", sw=5)
    save("ocr-software", 800, 600, body + left + right + block(400, 276, 74, 80, "#facc15") + mid(206, 506, "Scanned picture", 34, INK, True) + mid(206, 546, "of printed text", 32) + mid(594, 506, "Digital text", 34, INK, True) + mid(594, 546, "that you can edit", 32))

def parcel():                # a hand-held barcode reader scans the label on a parcel
    b = B(0, 0, 800, 600, "#e0e7ef") + B(0, 500, 800, 100, "#94a3b8") + P("M400 150 L720 110 L780 150 V470 L460 520 L400 470 Z", "#c08a4e", INK, 5) + P("M400 150 L460 190 L780 150 M460 190 V520", s=INK, sw=5) + P("M400 150 L720 110 L780 150 L460 190 Z", "#d9a566", INK, 5) + P("M548 130 L612 170 V240 L640 236 V166 L576 126 Z", "#e8c48f", "#a16207", 2)
    lab = R(0, 0, 210, 170, "#ffffff", 4, INK, 4) + lines(modules("ean8", "2000014")[0].replace("G", "1"), 18, 18, 174, 84) + P("M18 122 H180 M18 144 H130", s="#64748b", sw=8)
    b += f'<g transform="translate(500 280) skewY(-7)">{lab}</g>' + P("M282 262 L500 292 L708 262 L708 346 L500 372 Z", "#ef4444", "none", 0).replace("/>", ' opacity=".28"/>') + P("M502 332 L708 306", s="#dc2626", sw=6)
    gun = P("M90 250 C90 200 130 190 190 196 L286 236 V300 L180 296 C130 296 92 290 90 250 Z", "#1f2933", INK, 5) + R(272, 230, 22, 74, "#dc2626", 5, INK, 4) + P("M100 280 L176 292 L160 480 Q158 500 138 500 H86 Q64 500 68 478 Z", "#374151", INK, 5) + P("M180 300 L166 352", s="#f59e0b", sw=15)
    hand_ = "".join(R(60, 330 + i*38, 120, 36, SKIN, 18, INK, 4) for i in range(4)) + P("M0 380 L70 330 V480 L0 540 Z", "#1d4ed8", INK, 5)
    save("parcel-scan", 800, 600, b + gun + hand_)

if __name__ == "__main__":
    for f in (devices, barcodes, codes, qr_parts, epos, rfid, ocr_software, parcel): f()
