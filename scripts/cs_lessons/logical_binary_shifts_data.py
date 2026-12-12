"""Questions for the Logical Binary Shifts lesson. One source for the web activities, the worksheet and the
answer key. Every question is multiple choice, with the same rules as the unit tests (see mcq.py).
Written for 13-year-olds: short sentences, plain words."""
from mcq import choice, tf, pick3, spaced

# Activities on this page sit in a drop-down (open on tablet and desktop, closed on phones).
COLLAPSE = True


def shift(v, way, n):
    """Logical shift of an 8-bit value: empty places get 0s and bits pushed out are lost."""
    return (v << n) & 255 if way == "left" else v >> n


def b8(v):
    return spaced(format(v, "08b"))


def shift_wrong(v, way, n):
    """Wrong answers from common mistakes: shifting the other way, one place too few (or too many),
    wrapping the pushed-out bits round to the other end, and filling the empty places with 1s."""
    right = shift(v, way, n)
    other = "right" if way == "left" else "left"
    fill = ((1 << n) - 1) if way == "left" else (((1 << n) - 1) << (8 - n)) & 255
    rotate = ((v << n) | (v >> (8 - n))) & 255 if way == "left" else ((v >> n) | (v << (8 - n))) & 255
    cands = [shift(v, other, n), shift(v, way, n - 1) if n > 1 else shift(v, way, n + 1), rotate, right | fill,
             shift(v, way, n + 1)]
    return [b8(c) for c in pick3(right, cands, [(right + k) % 256 for k in range(1, 30)])]


def shift_explain(v, way, n):
    r = shift(v, way, n)
    lost = v ^ (shift(r, "right" if way == "left" else "left", n))
    note = (" A 1 was pushed out, so this answer is wrong." if lost else "")
    op = f"× {2 ** n}" if way == "left" else f"÷ {2 ** n}"
    return (f"Move every bit {n} place{'s' if n > 1 else ''} to the {way} and fill the empty "
            f"place{'s' if n > 1 else ''} with 0: {b8(v)} becomes {b8(r)}. In denary, {v} {op} = "
            f"{v * 2 ** n if way == 'left' else v / 2 ** n:g}, and the register now holds {r}.{note}")


QUICK = {
    "id": "a1",
    "title": "Activity 1: Quick check",
    "intro": "Answer these questions about logical shifts. Choose one answer for each question.",
    "items": [
        choice("What does a logical shift do?",
               "It moves every bit in a register the same number of places left or right",
               ["It adds 1 to the binary number", "It changes every 0 into 1 and every 1 into 0",
                "It swaps the first bit and the last bit"],
               "In a logical shift, all the bits move together, the same number of places, to the left or to the right."),
        choice("After a shift, what fills the empty places in the register?", "0",
               ["1", "The bits that were pushed out", "Nothing: the places stay empty"],
               "Empty places are always filled with 0. Bits that are pushed out are lost, not moved round."),
        choice("Shifting a binary number one place to the left is the same as…", "multiplying it by 2",
               ["dividing it by 2", "adding 2 to it", "multiplying it by 10"],
               "Every bit moves into a column worth twice as much, so the whole number doubles."),
        choice("Shifting a number three places to the right is the same as dividing it by…", "8", ["3", "6", "2"],
               "Each place to the right halves the number. Three places: 2 × 2 × 2 = 8, so you divide by 8."),
        choice("In an 8-bit register, which bit is the most significant bit (MSB)?",
               "The left-most bit (the 128 column)",
               ["The right-most bit (the 1 column)", "The bit in the middle", "Any bit that holds a 1"],
               "The MSB is the left-most bit. It has the biggest place value, 128."),
        tf("If only 0s are pushed out of the register, the answer is still correct.", True,
           "A 0 adds nothing to the value, so losing it does no harm. Only losing a 1 makes the answer wrong."),
        tf("A shift to the left can never cause an error.", False,
           "If a 1 is pushed out on the left, the answer is too big for 8 bits and the result is wrong."),
        choice("How many places to the left must you shift a number to multiply it by 16?", "4", ["16", "8", "2"],
               "Each place doubles the number: × 2, × 4, × 8, × 16. That is 4 places."),
    ],
}

# Own values: no 1 is pushed out in these, so every answer is correct.
BIN_SHIFTS = [(0b00101011, "left", 1), (0b00000111, "left", 3), (0b01100100, "right", 2),
              (0b11100000, "right", 4), (0b00101001, "left", 2), (0b10010000, "right", 3)]
DEN_SHIFTS = [(28, "left", 2), (96, "right", 3), (5, "left", 4), (144, "right", 4)]


def den_wrong(v, way, n):
    # multiplied instead of divided (or the other way round), one place too few, added or took away n
    cands = [v // 2 ** n if way == "left" else v * 2 ** n, shift(v, way, n - 1) if n > 1 else shift(v, way, n + 1),
             v + n if way == "left" else v - n]
    return [str(c) for c in pick3(shift(v, way, n), cands, range(1, 255))]


SHIFTING = {
    "id": "a2",
    "calc": True,
    "title": "Activity 2: Shifting",
    "intro": "Shift each 8-bit number, then choose the correct answer. Remember to fill the empty places with 0.",
    "items": [choice(f"Shift this number {n} place{'s' if n > 1 else ''} to the {way}. What is in the register now?",
                     b8(shift(v, way, n)), shift_wrong(v, way, n), shift_explain(v, way, n), code=b8(v))
              for v, way, n in BIN_SHIFTS] + [
        choice(f"A register holds {b8(v)} ({v}). It is shifted {n} places to the {way}. What denary value does it hold now?",
               shift(v, way, n), den_wrong(v, way, n), shift_explain(v, way, n))
        for v, way, n in DEN_SHIFTS],
}

LOST = {
    "id": "a3",
    "calc": True,
    "title": "Activity 3: Lost bits and mixed questions",
    "intro": "Answer these questions about lost bits, and about adding and then shifting. Choose one answer for each question.",
    "items": [
        choice("A register holds 1100 0001. It is shifted one place to the left. What happens?",
               "A 1 is pushed out, so the answer is wrong",
               ["The answer is correct: 193 × 2 = 386", "The register becomes 1111 1111", "Nothing is pushed out"],
               "The left-most 1 drops out. The register holds 1000 0010 = 130, but 193 × 2 = 386, which is too big for 8 bits."),
        choice("A register holds 0000 0111 (7). It is shifted two places to the right. What denary value does it hold now?",
               "1", ["1.75", "28", "3"],
               "0000 0111 becomes 0000 0001 = 1. 7 ÷ 4 = 1.75, but a register cannot hold the .75, because the two 1s "
               "that stood for it were pushed out."),
        tf("Shifting 1010 0000 two places to the right gives a correct answer.", True,
           "1010 0000 (160) becomes 0010 1000 (40). Only 0s were pushed out, and 160 ÷ 4 = 40."),
        choice("What is the largest number of places 0001 0110 can be shifted to the left before a 1 is lost?",
               "3", ["4", "2", "8"],
               "The left-most 1 is in the 16 column. Three shifts move it to the 128 column. A fourth shift would push it out."),
        choice("Add 0001 1010 and 0000 0111, then shift the answer two places to the left. What is in the register?",
               b8(shift(26 + 7, "left", 2)), shift_wrong(26 + 7, "left", 2),
               "0001 1010 + 0000 0111 = 0010 0001 (26 + 7 = 33). Shift two places left: 1000 0100 = 132, "
               "which is 33 × 4. Only 0s were pushed out, so the answer is correct."),
        choice("Add 0011 0000 and 0001 1000, then shift the answer three places to the right. What denary value is in the register?",
               "9", ["576", "18", "36"],
               "0011 0000 + 0001 1000 = 0100 1000 (48 + 24 = 72). Shift three places right: 0000 1001 = 9, which is 72 ÷ 8."),
        choice("Change 40 into 8-bit binary, then shift it two places to the left. What is in the register?",
               b8(shift(40, "left", 2)), shift_wrong(40, "left", 2),
               "40 = 0010 1000. Shift two places left: 1010 0000 = 160, which is 40 × 4."),
        tf("Shifting 1001 0010 (146) one place to the left gives the correct answer, 292.", False,
           "The left-most 1 is pushed out. The register holds 0010 0100 = 36. 292 is too big to fit in 8 bits."),
    ],
}

ACTIVITIES = [QUICK, SHIFTING, LOST]

# Starting values in the books' shift examples and activities (Hodder 1.1.5 and Activity 1.11; Cambridge pp. 18-19).
BOOK_VALUES = [21, 200, 24, 19, 17, 36, 104, 15, 29, 51, 75, 44, 236]

if __name__ == "__main__":
    mine = [v for v, _, _ in BIN_SHIFTS + DEN_SHIFTS] + [13, 184, 193, 7, 160, 22, 26, 33, 48, 72, 40, 146, 27, 18, 45]
    print("clashes with book values:", [v for v in mine if v in BOOK_VALUES] or "none")
    for v, way, n in BIN_SHIFTS + DEN_SHIFTS:
        assert shift(shift(v, way, n), "right" if way == "left" else "left", n) == v, f"a 1 is lost in {v} {way} {n}"
    assert shift(0b11000001, "left", 1) == 130 and shift(146, "left", 1) == 36 and shift(7, "right", 2) == 1
    for act in ACTIVITIES:
        for it in act["items"]:
            print(act["id"], it.get("code", ""), "|", it.get("correct", it.get("tf")), "|", it.get("wrong", ""))
