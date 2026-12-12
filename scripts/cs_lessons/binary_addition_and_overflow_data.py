"""Questions for the Binary Addition and Overflow lesson. One source for the web activities, the worksheet and
the answer key. Every question is multiple choice, with the same rules as the unit tests (see mcq.py)."""
from mcq import choice, tf, pick3, spaced

# Activities on this page sit in a drop-down (open on tablet and desktop, closed on phones).
COLLAPSE = True


def add_bits(x, y, n=8, rule11=False, skip_first_carry=False):
    """Add two n-bit numbers column by column. Returns (stored n-bit answer, carry out of the left column).
    rule11 and skip_first_carry copy two common mistakes, to make believable wrong answers."""
    a, b = format(x, f"0{n}b"), format(y, f"0{n}b")
    c, out, skipped = 0, "", False
    for i in range(n - 1, -1, -1):
        t = int(a[i]) + int(b[i]) + c
        if rule11 and t == 2:
            out, c = "1" + out, 1                       # mistake: 1 + 1 written as 1, carry 1
            continue
        c = t // 2
        if skip_first_carry and c and not skipped:
            c, skipped = 0, True                         # mistake: a carry is forgotten
        out = str(t % 2) + out
    return out, c


def add_wrong(x, y, n=8):
    """Three wrong answers made from common mistakes: no carries at all, one carry forgotten,
    1 + 1 written as 1 instead of 0, and the carried 1 put in the wrong column."""
    right = add_bits(x, y, n)[0]
    cands = [format(x ^ y, f"0{n}b"), add_bits(x, y, n, skip_first_carry=True)[0],
             add_bits(x, y, n, rule11=True)[0], format((x + y + (x & y)) % 2 ** n, f"0{n}b"),
             format((x + y - 1) % 2 ** n, f"0{n}b")]
    return [spaced(c) for c in pick3(right, cands, [format((x + y + k) % 2 ** n, f"0{n}b") for k in range(2, 30)])]


def add_explain(x, y, n=8):
    ans, carry = add_bits(x, y, n)
    carried = [2 ** k for k in range(1, n) if ((x + y) ^ x ^ y) & 2 ** k]
    names = ", ".join(map(str, carried[:-1])) + " and " + str(carried[-1]) if len(carried) > 1 else "".join(map(str, carried))
    cols = f"Carries of 1 go into the {names} column{'s' if len(carried) > 1 else ''}. " if carried else ""
    return f"{cols}Answer: {spaced(ans)}. Check in denary: {x} + {y} = {x + y}."


QUICK = {
    "id": "a1",
    "title": "Activity 1: Quick check",
    "intro": "Answer these questions about the rules of binary addition. Choose one answer for each question.",
    "items": [
        choice("What is 1 + 1 in binary?", "10", ["2", "11", "01"],
               "1 + 1 is two. Two in binary is 10: write 0 and carry 1."),
        choice("What is 1 + 1 + 1 in binary?", "11", ["3", "10", "111"],
               "1 + 1 + 1 is three. Three in binary is 11: write 1 and carry 1."),
        choice("A column adds up to 1 + 1. What do you write in the answer row, and what do you carry?",
               "Write 0, carry 1", ["Write 1, carry 0", "Write 1, carry 1", "Write 2, carry 0"],
               "1 + 1 = 10 in binary. The 0 goes in the answer row and the 1 is carried to the next column on the left."),
        tf("When you add two binary numbers, you start with the left-most column.", False,
           "Start with the right-most column (the 1 column), then work to the left, so each carry can be added to the next column."),
        choice("A column holds 1 + 0, and a 1 has been carried in from the column on its right. Which bit goes in the answer row?",
               "0", ["1", "2", "10"],
               "1 + 0 + 1 (the carry) = 10 in binary. Write 0 and carry 1 to the next column."),
        tf("In binary, you carry to the next column whenever a column adds up to 2 or more.", True,
           "A binary column can only hold 0 or 1, so any total of 2 or 3 passes a 1 to the column on its left."),
        choice("In a written binary addition, which row shows the bits passed to the next column on the left?",
               "The carry row", ["The answer row", "The place value row", "The second number"],
               "The carry row holds each 1 that is moved to the next column on the left."),
        choice("How can you check the answer to a binary addition?",
               "Change both numbers and the answer into denary, and check that the sum is right",
               ["Add the numbers again, starting from the left", "Count how many 1s are in the answer",
                "Change only the answer into hexadecimal"],
               "If the two denary numbers add up to the denary value of your answer, the binary addition is right."),
    ],
}

# Own values, with carries in every sum and no two answers the same. None are book values (see BOOK_PAIRS).
ADD_PAIRS = [(45, 30), (99, 57), (115, 46), (60, 85), (58, 39), (143, 77), (126, 9), (183, 54)]
ADD = {
    "id": "a2",
    "calc": True,
    "title": "Activity 2: Binary addition",
    "intro": "Add each pair of 8-bit binary numbers, then choose the correct answer. Show your carries as you work.",
    "items": [choice("Add these 8-bit binary numbers:", spaced(add_bits(x, y)[0]), add_wrong(x, y), add_explain(x, y),
                     code=f"{spaced(format(x, '08b'))} + {spaced(format(y, '08b'))}") for x, y in ADD_PAIRS] + [
        choice(f"Change {x} and {y} into 8-bit binary, then add them in binary. Which is the answer?",
               spaced(add_bits(x, y)[0]), add_wrong(x, y),
               f"{x} = {spaced(format(x, '08b'))} and {y} = {spaced(format(y, '08b'))}. " + add_explain(x, y))
        for x, y in [(73, 58), (110, 95)]],
}

OVERFLOW = {
    "id": "a3",
    "calc": True,
    "title": "Activity 3: Overflow",
    "intro": "Answer these questions about overflow errors. Choose one answer for each question. "
             "The last two questions are an extension: they go beyond the syllabus.",
    "items": [
        tf("An 8-bit register can store the denary number 256.", False,
           "The largest 8-bit number is 11111111 = 255. 256 needs a 9th bit, so it does not fit."),
        choice("What is the largest denary number that a 16-bit register can store?", "65535",
               ["65536", "32768", "16"],
               "2 to the power of 16 is 65536. The largest 16-bit number is one less: 65536 − 1 = 65535."),
        choice("Two 8-bit numbers are added, and there is a carry out of the 128 column. What does this show?",
               "An overflow error has happened", ["The answer is exactly 255", "The answer is negative",
                                                  "Nothing: the answer is correct"],
               "A carry out of the left-most column needs a 9th bit. The answer is more than 255, so it does not fit."),
        choice("Which of these denary sums would cause an overflow error in an 8-bit register?", "180 + 90",
               ["100 + 155", "200 + 50", "128 + 127"],
               "180 + 90 = 270, which is more than 255. The others are 255, 250 and 255, which all fit."),
        choice("What is stored in an 8-bit register after this addition?",
               "0001 0011, which is wrong because of an overflow error",
               ["0001 0011, which is the correct answer", "1 0001 0011, because all nine bits are stored",
                "1111 1111, because the register fills up with 1s"],
               "225 + 50 = 275, which needs nine bits: 1 0001 0011. Only the right-most eight bits are kept, "
               "0001 0011 = 19, so the stored answer is wrong.",
               code="1110 0001 + 0011 0010"),
        choice("A computer adds 200 and 100 in an 8-bit register. Which denary value ends up in the register?",
               "44", ["300", "255", "56"],
               "200 + 100 = 300 = 1 0010 1100 in binary. The 9th bit (256) is lost, so the register keeps "
               "0010 1100 = 300 − 256 = 44."),
        choice("Change 150 and 120 into 8-bit binary and add them. What happens?",
               "The answer needs 9 bits, so an overflow error happens",
               ["The answer is 270, which fits in 8 bits", "The answer is 1111 1111",
                "It fits, because each number is less than 255 on its own"],
               "150 = 1001 0110 and 120 = 0111 1000. The sum is 270 = 1 0000 1110, which needs a 9th bit."),
        tf("Overflow errors cannot happen in a 16-bit register, because it holds much bigger numbers.", False,
           "Every register has a limit. A 16-bit register overflows if an answer is more than 65535."),
        choice("Extension: add these 16-bit binary numbers.", spaced(add_bits(0x278D, 0x1466, 16)[0]),
               add_wrong(0x278D, 0x1466, 16), add_explain(0x278D, 0x1466, 16),
               code="0010 0111 1000 1101 + 0001 0100 0110 0110"),
        tf("Extension: adding these two numbers in a 16-bit register causes an overflow error.", True,
           "1111 0000 0000 0000 is 61440 and 0010 0000 0000 0000 is 8192. 61440 + 8192 = 69632, "
           "which is more than 65535, so a 17th bit is needed.",
           code="1111 0000 0000 0000 + 0010 0000 0000 0000"),
    ],
}

ACTIVITIES = [QUICK, ADD, OVERFLOW]

# Pairs used in the books' examples and activities (Hodder 1.1.4, Activities 1.8-1.10; Cambridge pp. 16-18).
BOOK_PAIRS = [(39, 74), (126, 62), (110, 222), (29, 102), (39, 63), (46, 77), (119, 63), (60, 51), (60, 123),
              (63, 63), (49, 63), (127, 127), (162, 59), (98, 15), (29, 88), (49, 100), (51, 171), (82, 69),
              (100, 140), (19, 139), (203, 30), (66, 166), (211, 35), (89, 175), (168, 99), (88, 215),
              (148, 30), (25, 67), (38, 87)]

if __name__ == "__main__":
    mine = ADD_PAIRS + [(73, 58), (110, 95), (154, 45), (218, 45), (93, 41), (225, 50), (200, 100), (150, 120)]
    print("clashes with book pairs:", [p for p in mine if p in BOOK_PAIRS or p[::-1] in BOOK_PAIRS] or "none")
    sums = [x + y for x, y in ADD_PAIRS + [(73, 58), (110, 95)]]
    assert len(set(sums)) == len(sums) and max(sums) <= 255, sums
    for x, y in ADD_PAIRS:
        assert (x & y) or ((x + y) ^ x ^ y), f"no carry in {x} + {y}"
    assert add_bits(225, 50)[0] == "00010011" and add_bits(200, 100)[0] == "00101100"
    for act in ACTIVITIES:
        for it in act["items"]:
            print(act["id"], it.get("code", ""), "|", it.get("correct", it.get("tf")), "|", it.get("wrong", ""))
