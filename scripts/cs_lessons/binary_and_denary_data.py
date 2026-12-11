"""Questions for the Binary and Denary lesson. One source for the web activities, the worksheet and the answer key."""

HEADS8 = [128, 64, 32, 16, 8, 4, 2, 1]


def spaced(bits):
    """Binary in groups of four for easy reading."""
    return " ".join(bits[i:i + 4] for i in range(0, len(bits), 4))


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
    "id": "a2",
    "title": "Activity 2: Quick check",
    "intro": "Answer these questions about binary and denary. Choose an answer or type it in the box.",
    "items": [
        {"kind": "choice", "ask": "Why do computers store data in binary?",
         "options": [("a", "Binary numbers are always shorter than denary numbers"),
                     ("b", "Each switch inside a computer can only be on or off"),
                     ("c", "Binary uses more digits than denary"),
                     ("d", "Denary numbers cannot be written down")],
         "answer": "b", "show": "Each switch inside a computer can only be on or off",
         "explain": "A switch has two states, on and off. These match the two binary digits, 1 and 0."},
        {"kind": "text", "ask": "What is the name for one binary digit (a single 1 or 0)?",
         "answer": "bit|a bit|binary digit|a binary digit", "show": "bit",
         "explain": "Bit is short for binary digit."},
        {"kind": "choice", "ask": "In the denary number 452, what is the digit 5 worth?",
         "options": [("a", "5"), ("b", "50"), ("c", "500"), ("d", "0.5")],
         "answer": "b", "show": "50",
         "explain": "The 5 is in the tens column, so it is worth 5 × 10 = 50."},
        {"kind": "choice", "yesno": True, "ask": "In binary, each column is worth twice as much as the column to its right.",
         "answer": "yes", "show": "Yes",
         "explain": "Binary is base 2. Moving one column to the left doubles the value: 1, 2, 4, 8, 16 and so on."},
        {"kind": "choice", "yesno": True, "ask": "The binary number 110 should be read aloud as “one hundred and ten”.",
         "answer": "no", "show": "No",
         "explain": "Denary words give the wrong value. Read binary one digit at a time: “one one zero”."},
        {"kind": "choice", "ask": "What is the value of the left-most column in an 8-bit binary number?",
         "options": [("a", "64"), ("b", "255"), ("c", "128"), ("d", "256")],
         "answer": "c", "show": "128",
         "explain": "The eight column values are 128, 64, 32, 16, 8, 4, 2 and 1."},
        {"kind": "number", "ask": "What is the largest denary number that can be stored in 8 bits?",
         "answer": "255", "explain": "11111111 = 128 + 64 + 32 + 16 + 8 + 4 + 2 + 1 = 255."},
        {"kind": "number", "ask": "What is the largest denary number that can be stored in 4 bits?",
         "answer": "15", "explain": "1111 = 8 + 4 + 2 + 1 = 15."},
        {"kind": "choice", "yesno": True, "ask": "When an odd denary number is converted into binary, the last bit is always 1.",
         "answer": "yes", "show": "Yes",
         "explain": "Only the 1 column can make a number odd. Every other place value is even, so an odd number needs a 1 in the 1 column."},
        {"kind": "number", "ask": "How many different digits does the denary number system use?",
         "answer": "10", "explain": "Denary uses the ten digits 0 to 9. That is why it is called base 10."},
    ],
}

B2D_LIST = ["0110", "1101", "00101101", "01010110", "10001011", "11000110", "01111100", "11101001",
            "0000001001100101", "0001010000001010"]
B2D = {
    "id": "a3",
    "title": "Activity 3: Binary into denary",
    "intro": "Convert each binary number into denary. Type the denary number in the box.",
    "items": [{"kind": "number", "code": spaced(b), "ask": f"{len(b)}-bit binary:",
               "answer": str(int(b, 2)), "explain": b2d_explain(b)} for b in B2D_LIST] + [
        {"kind": "number", "ask": "In a 16-bit binary number, what is the place value of the 11th column from the right?",
         "answer": "1024", "explain": "Start at 1 and double ten times: 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024."}],
}

D2B_LIST = [(11, 4), (5, 4), (37, 8), (92, 8), (150, 8), (177, 8), (205, 8), (64, 8), (700, 16), (3333, 16)]
D2B = {
    "id": "a4",
    "title": "Activity 4: Denary into binary",
    "intro": "Convert each denary number into binary. Use either method. Give the number of bits asked for, "
             "adding 0s on the left if you need to. You can leave spaces between groups of bits.",
    "items": [{"kind": "binary", "bits": bits, "code": str(n), "ask": f"Denary into {bits}-bit binary:",
               "answer": format(n, f"0{bits}b"), "show": spaced(format(n, f"0{bits}b")),
               "explain": d2b_explain(n, bits)} for n, bits in D2B_LIST],
}

BQUIZ_LIST = ["1010", "00110101", "10011001", "010110000110", "0000101110000011", "1001000001000001"]


def b2d_options(bits):
    """Four answers: the right one and three common slips (bits reversed, top column missed, units column missed)."""
    right = int(bits, 2)
    top = 2 ** (len(bits) - 1 - bits.index("1"))
    wrong = [int(bits[::-1], 2), right - top, right * 2]
    opts = {right}
    for w in wrong:
        while w in opts or w < 0:
            w += 1 if w >= 0 else 5
        opts.add(w)
    return right, sorted(opts)


QUIZ_POS = [2, 0, 3, 1, 0, 3]   # where the right answer sits (0 = a ... 3 = d), so the letters vary


def b2d_item(bits, pos):
    right, opts = b2d_options(bits)
    others = [o for o in opts if o != right]
    opts = others[:pos] + [right] + others[pos:]
    letters = "abcd"
    return {"kind": "choice", "code": spaced(bits), "ask": f"What is the denary value of this {len(bits)}-bit binary number?",
            "options": [(letters[i], str(v)) for i, v in enumerate(opts)],
            "answer": letters[opts.index(right)], "show": str(right), "explain": b2d_explain(bits)}


BQUIZ = {
    "id": "a1",
    "title": "Activity 1: Binary into denary quiz",
    "intro": "Work out the denary value of each binary number. Use the place values from the tables above, "
             "then choose the right answer.",
    "items": [b2d_item(b, QUIZ_POS[i]) for i, b in enumerate(BQUIZ_LIST)],
}

ACTIVITIES = [BQUIZ, QUICK, B2D, D2B]
