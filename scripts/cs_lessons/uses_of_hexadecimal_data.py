"""Questions for the Uses of Hexadecimal lesson. One source for the web activities, the worksheet and the answer key."""

# Activities on this page sit in a drop-down (open on tablet and desktop, closed on phones).
COLLAPSE = True


def spaced(bits):
    """Binary in groups of four for easy reading."""
    return " ".join(bits[i:i + 4] for i in range(0, len(bits), 4))


def hex_of(bits):
    return format(int(bits, 2), "0{}X".format(len(bits) // 4))


def b2h_explain(bits):
    groups = spaced(bits).split()
    pairs = ", ".join(f"{g} = {format(int(g, 2), 'X')}" for g in groups)
    return f"Split into groups of 4 bits: {pairs}. So the hex value is {hex_of(bits)}."


def mac_answers(parts):
    """Accept the three bytes with hyphens, colons, spaces or nothing between them."""
    return "|".join(sep.join(parts) for sep in ("-", ":", ""))


def colour(rgb):
    return "#" + "".join(format(v, "02X") for v in rgb)


def colour_explain(rgb):
    r, g, b = rgb
    def d(x):
        return f"{x} ({format(x, 'X')})" if x > 9 else str(x)
    steps = "; ".join(f"{n}: {v} ÷ 16 = {d(v // 16)} remainder {d(v % 16)}, so {format(v, '02X')}"
                      for n, v in (("red", r), ("green", g), ("blue", b)))
    return f"Change each value into two hex digits: {steps}. Put them in the order red, green, blue: {colour(rgb)}."


WHY = {
    "id": "a1",
    "title": "Activity 1: Why use hexadecimal?",
    "intro": "Answer these questions about why people use hexadecimal. Choose an answer or type it in the box.",
    "items": [
        {"kind": "choice", "ask": "What is the main reason people write binary data in hexadecimal?",
         "options": [("a", "Computers process hexadecimal faster than binary"),
                     ("b", "It is shorter and easier for people to read than binary"),
                     ("c", "Hexadecimal uses less memory inside the computer"),
                     ("d", "Hexadecimal can store negative numbers")],
         "answer": "b", "show": "It is shorter and easier for people to read than binary",
         "explain": "Hex is for people. The computer still stores and processes the data as binary."},
        {"kind": "number", "ask": "A register holds 32 bits. How many hex digits are needed to write its value?",
         "answer": "8", "explain": "One hex digit stands for 4 bits, so 32 ÷ 4 = 8 hex digits."},
        {"kind": "choice", "yesno": True, "ask": "Writing data in hexadecimal changes how it is stored in the computer's memory.",
         "answer": "no", "show": "No",
         "explain": "The data is always stored as binary. Hex is only a shorter way of showing it on a screen or on paper."},
        {"kind": "choice", "ask": "Why is hexadecimal better than denary for showing binary data?",
         "options": [("a", "Denary numbers cannot be stored by a computer"),
                     ("b", "Denary needs more digits than binary"),
                     ("c", "Each hex digit matches exactly 4 bits, so changing between them is quick"),
                     ("d", "Hexadecimal has no letters, so it is easier to type")],
         "answer": "c", "show": "Each hex digit matches exactly 4 bits, so changing between them is quick",
         "explain": "16 = 2 × 2 × 2 × 2, so every hex digit lines up with one group of 4 bits. Denary digits do not line up with bits."},
        {"kind": "text", "code": spaced("0110110000101111"), "ask": "Write this 16-bit memory value in hex:",
         "answer": "6C2F", "explain": b2h_explain("0110110000101111")},
        {"kind": "text", "code": spaced("11000000101010000000000100001010"), "ask": "Write this 32-bit register value in hex:",
         "answer": "C0A8010A", "explain": b2h_explain("11000000101010000000000100001010")},
        {"kind": "choice", "yesno": True, "ask": "A programmer expects the value 7E3B90D4. The register shows 7E3B9OD4. Do they match?",
         "answer": "no", "show": "No",
         "explain": "Look closely at the sixth character. The register shows the letter O, not the digit 0. O is not a hex digit, so something is wrong."},
        {"kind": "number", "ask": "Two 8-digit hex values are 5F02A9C1 and 5F02A3C1. Counting from the left, which digit is different?",
         "answer": "6", "explain": "5F02A9C1 and 5F02A3C1 match until the 6th digit: 9 in the first value, 3 in the second."},
    ],
}

NETWORK = {
    "id": "a2",
    "title": "Activity 2: MAC and IP addresses",
    "intro": "These addresses are made up for practice. Type your answer in the box or choose an answer.",
    "items": [
        {"kind": "text", "code": "3A-7C-11-0B-E4-95", "ask": "Type the manufacturer code in this MAC address:",
         "answer": mac_answers(["3A", "7C", "11"]), "show": "3A-7C-11",
         "explain": "The first three pairs (the first half) are the manufacturer code: 3A-7C-11."},
        {"kind": "text", "code": "3A-7C-11-0B-E4-95", "ask": "Type the serial code in this MAC address:",
         "answer": mac_answers(["0B", "E4", "95"]), "show": "0B-E4-95",
         "explain": "The last three pairs (the second half) are the serial code: 0B-E4-95."},
        {"kind": "number", "ask": "How many bits are there in a MAC address written as 12 hex digits?",
         "answer": "48", "explain": "Each hex digit is 4 bits, so 12 × 4 = 48 bits."},
        {"kind": "choice", "ask": "Two laptops were made by the same company. What is most likely to be the same in their MAC addresses?",
         "options": [("a", "The whole MAC address"), ("b", "The manufacturer code"),
                     ("c", "The serial code"), ("d", "Nothing at all")],
         "answer": "b", "show": "The manufacturer code",
         "explain": "Devices from the same company share a manufacturer code. The serial code is different on every device, so the whole address is unique."},
        {"kind": "choice", "ask": "Which of these is an IPv6 address?",
         "options": [("a", "192.168.20.4"), ("b", "4C-1F-A0-33-9B-D2"),
                     ("c", "2001:0db8:7a3c:0000:0000:91fe:0042:6b1d"), ("d", "#4C1FA0")],
         "answer": "c", "show": "2001:0db8:7a3c:0000:0000:91fe:0042:6b1d",
         "explain": "An IPv6 address is 8 groups of 4 hex digits, split by colons. 192.168.20.4 is an IPv4 address, 4C-1F-A0-33-9B-D2 is a MAC address and #4C1FA0 is a colour code."},
        {"kind": "number", "ask": "How many bits are there in an IPv6 address?",
         "answer": "128", "explain": "8 groups × 4 hex digits = 32 hex digits. 32 × 4 bits = 128 bits."},
        {"kind": "choice", "yesno": True, "ask": "IPv4 addresses are normally written in hexadecimal.",
         "answer": "no", "show": "No",
         "explain": "IPv4 addresses are normally written as four denary numbers from 0 to 255, split by full stops, such as 192.168.20.4. IPv6 addresses are written in hex."},
    ],
}

COLOUR_LIST = [(255, 165, 0), (0, 128, 128), (75, 0, 130), (220, 20, 60)]
COLOURS = {
    "id": "a3",
    "title": "Activity 3: HTML colour codes",
    "intro": "Answer these questions about colour codes. For a colour code, type six hex digits. You can type the # or leave it out.",
    "items": [
        *[{"kind": "text", "ask": f"Red {r}, green {g}, blue {b}. Type the colour code:",
           "answer": f"{colour((r, g, b))}|{colour((r, g, b))[1:]}", "show": colour((r, g, b)),
           "explain": colour_explain((r, g, b))} for r, g, b in COLOUR_LIST],
        {"kind": "number", "code": "#2E8B57", "ask": "What is the denary amount of green in this colour code?",
         "answer": "139", "explain": "The middle pair, 8B, is green. 8B = (8 × 16) + 11 = 128 + 11 = 139."},
        {"kind": "choice", "ask": "Which colour does #00FF00 show?",
         "options": [("a", "Red"), ("b", "Green"), ("c", "Blue"), ("d", "Black")],
         "answer": "b", "show": "Green",
         "explain": "The pairs are red, green, blue. Red is 00 (none), green is FF (full) and blue is 00 (none), so the colour is pure green."},
        {"kind": "choice", "ask": "Which colour code shows white?",
         "options": [("a", "#000000"), ("b", "#FF0000"), ("c", "#FFFFFF"), ("d", "#0000FF")],
         "answer": "c", "show": "#FFFFFF",
         "explain": "White is full red, full green and full blue mixed together: FF, FF and FF. #000000 is black."},
        {"kind": "choice", "ask": "How many different colours can six-digit colour codes show?",
         "options": [("a", "256"), ("b", "768"), ("c", "65,536"), ("d", "16,777,216")],
         "answer": "d", "show": "16,777,216",
         "explain": "Each of red, green and blue has 256 possible values (00 to FF). 256 × 256 × 256 = 16,777,216."},
    ],
}

ACTIVITIES = [WHY, NETWORK, COLOURS]

# Values used in the three source books' examples and activities on this topic, so no question repeats one.
BOOK_VALUES = ["D2AF", "001CB3", "4F25FE", "001422", "004096", "00A0C9", "109.108.158.1",
               "a8fb:7a88:fff0:0fff:3d21:2085:66fb:f0fa", "FF9966", "B18904", "FF8000", "FF00FF",
               "9CBB8EE2F5A", "9CBB96E2F5A", (53, 55, 139), (201, 122, 204), (12, 111, 81)]

if __name__ == "__main__":
    mine = ["6C2F", "C0A8010A", "7E3B90D4", "5F02A9C1", "3A7C11", "0BE495", "2E8B57",
            *[colour(c)[1:] for c in COLOUR_LIST], *COLOUR_LIST]
    print("clashes with book values:", [v for v in mine if v in BOOK_VALUES] or "none")
    assert format(int("0110110000101111", 2), "04X") == "6C2F"
    assert format(int("11000000101010000000000100001010", 2), "08X") == "C0A8010A"
    assert int("8B", 16) == 139
    for act in ACTIVITIES:
        for it in act["items"]:
            print(act["id"], it.get("code", ""), "->", it.get("show", it["answer"]), "|", it["explain"])
