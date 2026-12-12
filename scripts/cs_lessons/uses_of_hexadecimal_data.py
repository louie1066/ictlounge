"""Questions for the Uses of Hexadecimal lesson. One source for the web activities, the worksheet and the answer key.
Every question is multiple choice, with the same rules as the unit tests (see mcq.py)."""
from mcq import choice, tf, hex_digits_wrong, hex_denary_wrong

# Activities on this page sit in a drop-down (open on tablet and desktop, closed on phones).
COLLAPSE = True


from mcq import spaced


def hex_of(bits):
    return format(int(bits, 2), "0{}X".format(len(bits) // 4))


def b2h_explain(bits):
    groups = spaced(bits).split()
    pairs = ", ".join(f"{g} = {format(int(g, 2), 'X')}" for g in groups)
    return f"Split into groups of 4 bits: {pairs}. So the hex value is {hex_of(bits)}."


def colour(rgb):
    return "#" + "".join(format(v, "02X") for v in rgb)


def colour_wrong(rgb):
    """Wrong colour codes: the pairs in the order blue, green, red; the two digits of each pair swapped;
    and one pair one hex digit out."""
    r, g, b = rgb
    code = colour(rgb)
    out = [colour((b, g, r)), "#" + "".join(format(v, "02X")[::-1] for v in rgb),
           colour((r, (g + 16) % 256, b)), colour(((r + 16) % 256, g, b))]
    return [c for c in dict.fromkeys(out) if c != code][:3]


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
    "intro": "Answer these questions about why people use hexadecimal. Choose one answer for each question.",
    "items": [
        choice("What is the main reason people write binary data in hexadecimal?",
               "It is shorter and easier for people to read than binary",
               ["Computers process hexadecimal faster than binary", "Hexadecimal uses less memory inside the computer",
                "Hexadecimal can store negative numbers"],
               "Hex is for people. The computer still stores and processes the data as binary."),
        choice("A register holds 32 bits. How many hex digits are needed to write its value?", "8", ["4", "16", "32"],
               "One hex digit stands for 4 bits, so 32 ÷ 4 = 8 hex digits."),
        tf("Writing data in hexadecimal changes how it is stored in the computer's memory.", False,
           "The data is always stored as binary. Hex only changes how the value is shown to people."),
        choice("Why is hexadecimal better than denary for showing binary data?",
               "Each hex digit matches exactly 4 bits, so changing between them is quick",
               ["Denary numbers cannot be stored by a computer", "Denary needs more digits than binary",
                "Hexadecimal has no letters, so it is easier to type"],
               "16 = 2 × 2 × 2 × 2, so every hex digit lines up with one group of 4 bits. Denary digits do not line up with bits."),
        choice("What is this 16-bit memory value in hex?", "6C2F", hex_digits_wrong("6C2F"),
               b2h_explain("0110110000101111"), code=spaced("0110110000101111")),
        choice("What is this 32-bit register value in hex?", "C0A8010A", hex_digits_wrong("C0A8010A"),
               b2h_explain("11000000101010000000000100001010"), code=spaced("11000000101010000000000100001010")),
        tf("A programmer expects the value 7E3B90D4. The register shows 7E3B9OD4. The two values match.", False,
           "Look closely at the sixth character. The register shows the letter O, not the digit 0. O is not a hex digit, so something is wrong."),
        choice("Two 8-digit hex values are 5F02A9C1 and 5F02A3C1. Counting from the left, which digit is different?",
               "The 6th digit", ["The 5th digit", "The 7th digit", "The 3rd digit"],
               "5F02A9C1 and 5F02A3C1 match until the 6th digit: 9 in the first value, 3 in the second."),
    ],
}

NETWORK = {
    "id": "a2",
    "title": "Activity 2: MAC and IP addresses",
    "intro": "These addresses are made up for practice. Choose one answer for each question.",
    "items": [
        choice("What is the manufacturer code in this MAC address?", "3A-7C-11", ["0B-E4-95", "3A-7C", "7C-11-0B"],
               "The first three pairs (the first half) are the manufacturer code: 3A-7C-11.", code="3A-7C-11-0B-E4-95"),
        choice("What is the serial code in this MAC address?", "0B-E4-95", ["3A-7C-11", "E4-95", "11-0B-E4"],
               "The last three pairs (the second half) are the serial code: 0B-E4-95.", code="3A-7C-11-0B-E4-95"),
        choice("How many bits are there in a MAC address written as 12 hex digits?", "48", ["12", "24", "96"],
               "Each hex digit is 4 bits, so 12 × 4 = 48 bits."),
        choice("Two laptops were made by the same company. What is most likely to be the same in their MAC addresses?",
               "The manufacturer code", ["The whole MAC address", "The serial code", "Nothing at all"],
               "Devices from the same company share a manufacturer code. The serial code is different on every device, so the whole address is unique."),
        choice("Which of these is an IPv6 address?", "2001:0db8:7a3c:0000:0000:91fe:0042:6b1d",
               ["192.168.20.4", "4C-1F-A0-33-9B-D2", "#4C1FA0"],
               "An IPv6 address is 8 groups of 4 hex digits, split by colons. 192.168.20.4 is an IPv4 address, 4C-1F-A0-33-9B-D2 is a MAC address and #4C1FA0 is a colour code."),
        choice("How many bits are there in an IPv6 address?", "128", ["32", "64", "48"],
               "8 groups × 4 hex digits = 32 hex digits. 32 × 4 bits = 128 bits."),
        tf("IPv4 addresses are normally written in hexadecimal.", False,
           "IPv4 addresses are normally written as four denary numbers from 0 to 255, split by full stops, such as 192.168.20.4. IPv6 addresses are written in hex."),
    ],
}

COLOUR_LIST = [(255, 165, 0), (0, 128, 128), (75, 0, 130), (220, 20, 60)]
COLOURS = {
    "id": "a3",
    "title": "Activity 3: HTML colour codes",
    "intro": "Answer these questions about colour codes. Choose one answer for each question.",
    "items": [
        *[choice(f"Red {r}, green {g}, blue {b}. Which is the colour code?", colour((r, g, b)), colour_wrong((r, g, b)),
                 colour_explain((r, g, b))) for r, g, b in COLOUR_LIST],
        choice("What is the denary amount of green in this colour code?", "139", hex_denary_wrong("8B"),
               "The middle pair, 8B, is green. 8B = (8 × 16) + 11 = 128 + 11 = 139.", code="#2E8B57"),
        choice("Which colour does #00FF00 show?", "Green", ["Red", "Blue", "Black"],
               "The pairs are red, green, blue. Red is 00 (none), green is FF (full) and blue is 00 (none), so the colour is pure green."),
        choice("Which colour code shows white?", "#FFFFFF", ["#000000", "#FF0000", "#0000FF"],
               "White is full red, full green and full blue mixed together: FF, FF and FF. #000000 is black."),
        choice("How many different colours can six-digit colour codes show?", "16,777,216", ["256", "768", "65,536"],
               "Each of red, green and blue has 256 possible values (00 to FF). 256 × 256 × 256 = 16,777,216."),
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
            print(act["id"], it.get("code", ""), "|", it.get("correct", it.get("tf")), "|", it.get("wrong", ""))
