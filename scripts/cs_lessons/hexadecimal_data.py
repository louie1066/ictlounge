"""Questions for the Hexadecimal lesson. One source for the web activities, the worksheet and the answer key.
Every question is multiple choice, with the same rules as the unit tests (see mcq.py)."""
from mcq import choice, tf, pick3, binary_wrong, hex_digits_wrong, hex_denary_wrong

# Activities on this page sit in a drop-down (open on tablet and desktop, closed on phones).
COLLAPSE = True

HEX_VALUES = {"A": 10, "B": 11, "C": 12, "D": 13, "E": 14, "F": 15}


from mcq import spaced


def padded(bits):
    """Add 0s on the left so the bits split into groups of four."""
    return bits.zfill(-(-len(bits) // 4) * 4)


def digit_value(d):
    return HEX_VALUES.get(d, int(d, 16))


def b2h_wrong(bits):
    """Wrong hex answers: grouping the bits from the left (0s added on the wrong side), digits in the wrong
    order, and one digit out by one."""
    h = format(int(bits, 2), "X")
    pad = -len(bits) % 4
    left = format(int(bits + "0" * pad, 2), "X") if pad else None
    return pick3(h, [left] + hex_digits_wrong(h), [])


def b2h_explain(bits):
    groups = spaced(padded(bits)).split()
    pad = "" if len(bits) % 4 == 0 else f"Add 0s on the left to make groups of four: {' '.join(groups)}. "
    pairs = ", ".join(f"{g} = {format(int(g, 2), 'X')}" for g in groups)
    return f"{pad}{pairs}. So the answer is {format(int(bits, 2), 'X')}."


def h2b_explain(h):
    pairs = ", ".join(f"{d} = {format(int(d, 16), '04b')}" for d in h)
    return f"Write each hex digit as 4 bits: {pairs}."


def h2d_explain(h):
    n = len(h)
    parts = [(16 ** (n - 1 - i), d) for i, d in enumerate(h)]
    sums = " + ".join(f"({digit_value(d)} × {p})" for p, d in parts)
    return f"{sums} = {int(h, 16)}."


def d2h_explain(num):
    steps, n = [], num
    while n > 0:
        q, r = divmod(n, 16)
        steps.append(f"{n} ÷ 16 = {q} remainder {r}" + (f" ({format(r, 'X')})" if r > 9 else ""))
        n = q
    return f"{'; '.join(steps)}. Read the remainders from the bottom to the top: {format(num, 'X')}."


QUICK = {
    "id": "a1",
    "title": "Activity 1: Quick check",
    "intro": "Answer these questions about the hexadecimal number system. Choose one answer for each question.",
    "items": [
        choice("How many different digits does the hexadecimal system use?", "16", ["10", "15", "6"],
               "Hexadecimal uses 0 to 9 and A to F. That is 16 digits, so it is called base 16."),
        choice("Which hexadecimal digit stands for the denary number 13?", "D", ["B", "C", "E"],
               "A = 10, B = 11, C = 12, D = 13."),
        choice("What is the denary value of the hexadecimal digit E?", "14", ["13", "15", "5"],
               "A = 10, B = 11, C = 12, D = 13, E = 14, F = 15."),
        choice("Why does hexadecimal use the letters A to F?",
               "So each of the values 10 to 15 can be written with one symbol",
               ["Letters are easier for a computer to process than numbers", "Hexadecimal is used to store text",
                "There are only six numbers bigger than 9"],
               "Each hex column holds one digit. 10 to 15 need two denary digits, so the letters A to F are used instead."),
        choice("How many bits does one hexadecimal digit stand for?", "4", ["2", "8", "16"],
               "16 = 2 × 2 × 2 × 2, so 4 bits give exactly 16 patterns, from 0000 (0) to 1111 (F)."),
        choice("What is the place value of the third column from the right in a hexadecimal number?",
               "256", ["100", "32", "4096"],
               "Start at 1 and multiply by 16 each time: 1, 16, 256, 4096."),
        tf("Every hexadecimal number has at least one letter in it.", False,
           "Many hex numbers only use the digits 0 to 9. For example, hex 25 is a hex number with no letters (it means 37 in denary)."),
        tf("A computer processes hexadecimal numbers directly, without changing them into binary.", False,
           "Computers only process binary. Hexadecimal is a shorter way for people to write binary."),
        choice("What is the largest number you can write with two hexadecimal digits?", "FF (denary 255)",
               ["99 (denary 99)", "FF (denary 30)", "1F (denary 31)"],
               "F is the largest digit. FF = (15 × 16) + 15 = 255, the same as the 8-bit binary number 11111111."),
    ],
}

B2H_LIST = ["1110", "00111001", "10100111", "11011100", "101101", "1011000110",
            "0100111010110001", "1111000000101101"]
B2H = {
    "id": "a2",
    "calc": True,
    "title": "Activity 2: Binary into hexadecimal",
    "intro": "Convert each binary number into hexadecimal, then choose the correct answer. Split the bits into groups of four, starting from the right.",
    "items": [choice(f"Convert this {len(b)}-bit binary number into hexadecimal:", format(int(b, 2), "X"),
                     b2h_wrong(b), b2h_explain(b), code=spaced(b) if len(b) % 4 == 0 else b) for b in B2H_LIST],
}

H2B_LIST = ["B", "3D", "8A", "E6", "1F4", "C07", "5B2E", "90FC"]
H2B = {
    "id": "a3",
    "calc": True,
    "title": "Activity 3: Hexadecimal into binary",
    "intro": "Convert each hexadecimal number into binary, then choose the correct answer. Each hex digit is 4 bits.",
    "items": [choice(f"Convert this hexadecimal number into {4 * len(h)}-bit binary:",
                     spaced(format(int(h, 16), f"0{4 * len(h)}b")), binary_wrong(int(h, 16), 4 * len(h)),
                     h2b_explain(h), code=h) for h in H2B_LIST],
}

H2D_LIST = ["2A", "7E", "C3", "F0", "3B1", "4E2", "D05", "2F0A"]
H2D = {
    "id": "a4",
    "calc": True,
    "title": "Activity 4: Hexadecimal into denary",
    "intro": "Convert each hexadecimal number into denary, then choose the correct answer.",
    "items": [choice("Convert this hexadecimal number into denary:", int(h, 16), hex_denary_wrong(h),
                     h2d_explain(h), code=h) for h in H2D_LIST],
}

D2H_LIST = [75, 200, 31, 250, 700, 1500, 4100, 9999]
D2H = {
    "id": "a5",
    "calc": True,
    "title": "Activity 5: Denary into hexadecimal",
    "intro": "Convert each denary number into hexadecimal, using either method, then choose the correct answer.",
    "items": [choice("Convert this denary number into hexadecimal:", format(n, "X"), hex_digits_wrong(format(n, "X")),
                     d2h_explain(n), code=str(n)) for n in D2H_LIST],
}

ACTIVITIES = [QUICK, B2H, H2B, H2D, D2H]

# Every question in the three source books' hex activities, so no activity question repeats one.
BOOK_QUESTIONS = {
    "binary": ["11000011", "11110111", "1001111111", "10011101110", "000111100001", "100010011110",
               "0010011111110", "0111010011100", "1111111101111101", "00110011110101110",
               "1010111110100000", "100111010001"],
    "hex": ["6C", "59", "AA", "A00", "40E", "BA6", "9CC", "40AA", "DA47", "1AB0", "6B", "9C", "4A", "FF",
            "1FF", "A01", "BB4", "CA8", "12AE", "AD89", "A0", "B4", "A040", "ABCD", "A2", "3AC"],
    "denary": [98, 227, 490, 511, 826, 1000, 2634, 3743, 4007, 5000, 100, 350],
}

if __name__ == "__main__":
    clash = ([b for b in B2H_LIST if b in BOOK_QUESTIONS["binary"]]
             + [h for h in H2B_LIST + H2D_LIST if h in BOOK_QUESTIONS["hex"]]
             + [n for n in D2H_LIST if n in BOOK_QUESTIONS["denary"]])
    print("clashes with book questions:", clash or "none")
    for act in ACTIVITIES:
        for it in act["items"]:
            print(act["id"], it.get("code", ""), "|", it.get("correct", it.get("tf")), "|", it.get("wrong", ""))
