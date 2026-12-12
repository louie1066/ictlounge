"""Questions for the Two's Complement lesson. One source for the web activities, the worksheet and the answer key.
Every question is multiple choice, with the same rules as the unit tests (see mcq.py).
Written for 13-year-olds: short sentences, plain words."""
from mcq import choice, tf, pick3, spaced

# Activities on this page sit in a drop-down (open on tablet and desktop, closed on phones).
COLLAPSE = True


def enc(n, k=8):
    """n as a k-bit two's complement bit string."""
    return format(n & ((1 << k) - 1), f"0{k}b")


def dec(bits):
    """The denary value of a two's complement bit string."""
    return int(bits, 2) - (1 << len(bits) if bits[0] == "1" else 0)


def heads(k=8):
    return [-(2 ** (k - 1))] + [2 ** i for i in range(k - 2, -1, -1)]


def to_denary_explain(bits):
    parts = [h for h, b in zip(heads(len(bits)), bits) if b == "1"]
    sums = " + ".join(str(p) for p in parts).replace("+ -", "− ").replace("-", "−")
    sign = "The left-most bit is 1, so the number is negative. " if bits[0] == "1" else \
        "The left-most bit is 0, so the number is positive. "
    return f"{sign}Add the column values that hold a 1: {sums} = {str(dec(bits)).replace('-', '−')}."


def to_denary_wrong(bits):
    """Mistakes: reading the left-most column as +128, making the number negative by just adding a minus sign
    to the other bits, and being one out (as if 1 was not added). For a positive number: a minus sign added."""
    v, u = dec(bits), int(bits, 2)
    if bits[0] == "1":
        cands = [u, -(u & ((1 << (len(bits) - 1)) - 1)), v - 1, v + 1]
    else:
        cands = [-v, v + 2 ** (len(bits) - 1), v - 1, v + 1]
    return [str(c).replace("-", "−") for c in pick3(v, cands, [])]


def to_twos_explain(n, k=8):
    if n >= 0:
        return f"{n} is positive, so write it as normal binary with a 0 in the left-most column: {spaced(enc(n, k))}."
    pos = format(-n, f"0{k}b")
    inv = format(~(-n) & ((1 << k) - 1), f"0{k}b")
    return (f"Write +{-n} in binary: {spaced(pos)}. Swap the 0s and 1s: {spaced(inv)}. Add 1: {spaced(enc(n, k))}. "
            f"Check: {to_denary_explain(enc(n, k)).split(': ')[1]}")


def to_twos_wrong(n, k=8):
    """Mistakes: forgetting to add 1, writing the positive number with a 1 in front (sign bit only),
    writing the positive number, and adding 1 before swapping the bits."""
    m = (1 << k) - 1
    if n >= 0:
        cands = [enc(-n, k), format(n | (1 << (k - 1)), f"0{k}b"), format(~n & m, f"0{k}b")]
    else:
        cands = [format(~(-n) & m, f"0{k}b"), format((-n) | (1 << (k - 1)), f"0{k}b"), format(-n, f"0{k}b"),
                 format(~(-n + 1) & m, f"0{k}b")]
    return [spaced(c) for c in pick3(enc(n, k), cands, [])]


def neg(n):
    return str(n).replace("-", "−")


QUICK = {
    "id": "a1",
    "title": "Activity 1: Quick check",
    "intro": "Answer these questions about two's complement. Choose one answer for each question.",
    "items": [
        choice("Why can't a computer just put a minus sign in front of a binary number?",
               "Binary can only use the digits 0 and 1",
               ["Minus signs take up too much memory", "Computers cannot work with negative numbers",
                "A minus sign would make the number too big"],
               "Everything a computer stores is made of 0s and 1s. There is no symbol for a minus sign, so another way is needed."),
        choice("In 8-bit two's complement, what is the left-most column worth?", "−128", ["128", "−1", "−64"],
               "Only the left-most column changes. It is worth −128 instead of 128. The other columns stay the same."),
        choice("An 8-bit two's complement number starts with a 1. What does this tell you?", "The number is negative",
               ["The number is positive", "The number is odd", "The number is bigger than 128"],
               "A 1 in the −128 column always makes the total negative, because the other columns can only add up to 127."),
        choice("What is the largest number that 8-bit two's complement can hold?", "+127", ["+128", "+255", "+256"],
               "The largest is 0111 1111: 64 + 32 + 16 + 8 + 4 + 2 + 1 = 127."),
        choice("What is the smallest (most negative) number that 8-bit two's complement can hold?", "−128",
               ["−127", "−255", "−256"],
               "The smallest is 1000 0000: −128, with nothing added."),
        tf("A positive number from 0 to 127 looks the same in two's complement as in normal binary.", True,
           "Positive numbers have a 0 in the −128 column, so they are written exactly as before."),
        choice("What does it mean to invert a binary number?", "Swap every 0 for a 1 and every 1 for a 0",
               ["Write the bits in the reverse order", "Add 1 to the number", "Shift every bit one place to the left"],
               "Inverting flips every bit: each 0 becomes 1 and each 1 becomes 0."),
        tf("To make −20, you can write +20 in binary and then change only the left-most bit to 1.", False,
           "That gives 1001 0100, which is −128 + 16 + 4 = −108. The right way: 0001 0100, swap to 1110 1011, add 1 to get 1110 1100 (−20)."),
    ],
}

TO_DENARY = ["01100101", "00111001", "10001100", "10100101", "11111100", "11011000", "10110011", "11100110",
             "10000000", "11000110"]
TO_DEN = {
    "id": "a2",
    "calc": True,
    "title": "Activity 2: Two's complement into denary",
    "intro": "Each number is in 8-bit two's complement. Change it into denary, then choose the correct answer.",
    "items": [choice("Change this two's complement number into denary:", neg(dec(b)), to_denary_wrong(b),
                     to_denary_explain(b), code=spaced(b)) for b in TO_DENARY],
}

TO_TWOS_LIST = [73, -12, -37, -60, -99, -2, -115, -70]
TO_TWOS = {
    "id": "a3",
    "calc": True,
    "title": "Activity 3: Denary into two's complement",
    "intro": "Change each denary number into two's complement, using either method, then choose the correct answer. "
             "The last two questions are an extension: they go beyond the syllabus.",
    "items": [choice("Change this denary number into 8-bit two's complement:", spaced(enc(n)), to_twos_wrong(n),
                     to_twos_explain(n), code=neg(n)) for n in TO_TWOS_LIST] + [
        choice("Extension: change this denary number into 4-bit two's complement (columns −8, 4, 2, 1):",
               enc(-3, 4), [w.replace(" ", "") for w in to_twos_wrong(-3, 4)], to_twos_explain(-3, 4), code="−3"),
        choice("Extension: change this denary number into 12-bit two's complement (left-most column −2048):",
               spaced(enc(-500, 12)), to_twos_wrong(-500, 12), to_twos_explain(-500, 12), code="−500"),
    ],
}

ACTIVITIES = [QUICK, TO_DEN, TO_TWOS]

# Values in the books' two's complement examples and activities (Hodder 1.1.6, Activities 1.12-1.14; Cambridge p. 20).
BOOK_BINARY = ["00110011", "11001111", "00010011", "00000100", "00100110", "01111101", "01101110", "00111111",
               "01010101", "01001100", "01111110", "00001111", "01000001", "00011110", "01110001", "01111000",
               "10010011", "11100100", "11110101", "01000011", "10111101", "10110001", "11001101", "10111110",
               "11101111", "10000111", "10100000", "11111001", "10101111", "11111111", "10000001", "11110110",
               "11011101"]
BOOK_DENARY = [51, -49, 19, 4, 38, 125, 110, 63, 39, 66, 88, 102, 111, 77, 20, 49, 56, -109, -28, -11, 67, -67,
               -79, 6, -6, 1676, -1676, -18, -31, -47, -63, -88, -92, -100, -1, -16, -127, -35, -150]

if __name__ == "__main__":
    mine_b = TO_DENARY + ["11010011", "10011010", "11101010", "01011001"]
    mine_d = TO_TWOS_LIST + [45, -45, -102, -22, 89, -5, -1000, -3, -500] + [dec(b) for b in TO_DENARY]
    print("clashes:", [b for b in mine_b if b in BOOK_BINARY] + [n for n in mine_d if n in BOOK_DENARY] or "none")
    for n in TO_TWOS_LIST + [-45, -3, -500]:
        k = 4 if n == -3 else 12 if n == -500 else 8
        assert dec(enc(n, k)) == n
    for act in ACTIVITIES:
        for it in act["items"]:
            print(act["id"], it.get("code", ""), "|", it.get("correct", it.get("tf")), "|", it.get("wrong", ""))
