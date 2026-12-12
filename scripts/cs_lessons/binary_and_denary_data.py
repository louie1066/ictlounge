"""Questions for the Binary and Denary lesson. One source for the web activities, the worksheet and the answer key.
Every question is multiple choice, with the same rules as the unit tests (see mcq.py)."""
from mcq import choice, tf, denary_wrong, binary_wrong

# Activities on this page sit in a drop-down (open on tablet and desktop, closed on phones).
COLLAPSE = True

HEADS8 = [128, 64, 32, 16, 8, 4, 2, 1]


from mcq import spaced


def b2d_explain(bits):
    n = len(bits)
    cols = [2 ** (n - 1 - i) for i, b in enumerate(bits) if b == "1"]
    return f"Add the column values that have a 1: {' + '.join(map(str, cols))} = {sum(cols)}."


def d2b_explain(num, bits):
    parts = []
    left = num
    for p in [2 ** k for k in range(bits - 1, -1, -1)]:
        if p <= left:
            parts.append(p)
            left -= p
    word = "column" if len(parts) == 1 else "columns"
    return (f"{num} = {' + '.join(map(str, parts))}. Put a 1 in the {', '.join(map(str, parts))} {word} "
            f"and a 0 in every other column: {spaced(format(num, f'0{bits}b'))}.")


QUICK = {
    "id": "a1",
    "title": "Activity 1: Quick check",
    "intro": "Answer these questions about binary and denary. Choose one answer for each question.",
    "items": [
        choice("Why do computers store data in binary?",
               "Each switch inside a computer can only be on or off",
               ["Binary numbers are always shorter than denary numbers", "Binary uses more digits than denary",
                "Denary numbers cannot be written down"],
               "A switch has two states, on and off. These match the two binary digits, 1 and 0."),
        choice("What is the name for one binary digit (a single 1 or 0)?", "Bit", ["Byte", "Nibble", "Register"],
               "Bit is short for binary digit. A nibble is 4 bits and a byte is 8 bits."),
        choice("In the denary number 452, what is the digit 5 worth?", "50", ["5", "500", "0.5"],
               "The 5 is in the tens column, so it is worth 5 × 10 = 50."),
        tf("In binary, each column is worth twice as much as the column to its right.", True,
           "Binary is base 2. Moving one column to the left doubles the value: 1, 2, 4, 8, 16 and so on."),
        tf("The binary number 110 should be read aloud as “one hundred and ten”.", False,
           "Denary words give the wrong value. Read binary one digit at a time: “one one zero”."),
        choice("What is the value of the left-most column in an 8-bit binary number?", "128", ["64", "255", "256"],
               "The eight column values are 128, 64, 32, 16, 8, 4, 2 and 1."),
        choice("What is the largest denary number that can be stored in 8 bits?", "255", ["256", "128", "100"],
               "11111111 = 128 + 64 + 32 + 16 + 8 + 4 + 2 + 1 = 255."),
        choice("What is the largest denary number that can be stored in 4 bits?", "15", ["16", "8", "4"],
               "1111 = 8 + 4 + 2 + 1 = 15."),
        tf("When an odd denary number is converted into binary, the last bit is always 1.", True,
           "Only the 1 column can make a number odd. Every other place value is even, so an odd number needs a 1 in the 1 column."),
        choice("How many different digits does the denary number system use?", "10", ["9", "2", "16"],
               "Denary uses the ten digits 0 to 9. That is why it is called base 10."),
    ],
}

B2D_LIST = ["0110", "1101", "00101101", "01010110", "10001011", "11000110", "01111100", "11101001",
            "0000001001100101", "0001010000001010"]
B2D = {
    "id": "a2",
    "calc": True,
    "title": "Activity 2: Binary into denary",
    "intro": "Convert each binary number into denary, then choose the correct answer.",
    "items": [choice(f"Convert this {len(b)}-bit binary number into denary:", int(b, 2), denary_wrong(b),
                     b2d_explain(b), code=spaced(b)) for b in B2D_LIST] + [
        choice("In a 16-bit binary number, what is the place value of the 11th column from the right?",
               "1024", ["2048", "512", "11"],
               "Start at 1 and double ten times: 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024.")],
}

D2B_LIST = [(11, 4), (5, 4), (37, 8), (92, 8), (150, 8), (177, 8), (205, 8), (64, 8), (700, 16), (3333, 16)]
D2B = {
    "id": "a3",
    "calc": True,
    "title": "Activity 3: Denary into binary",
    "intro": "Convert each denary number into binary, using either method, then choose the correct answer.",
    "items": [choice(f"Convert this denary number into {bits}-bit binary:", spaced(format(n, f"0{bits}b")),
                     binary_wrong(n, bits), d2b_explain(n, bits), code=str(n)) for n, bits in D2B_LIST],
}

ACTIVITIES = [QUICK, B2D, D2B]

if __name__ == "__main__":
    for act in ACTIVITIES:
        for it in act["items"]:
            print(act["id"], it.get("code", ""), "|", it.get("correct", it.get("tf")), "|", it.get("wrong", ""))
