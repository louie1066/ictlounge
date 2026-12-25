"""Questions for the Measuring Data Storage lesson (syllabus 1.3.1). One source for the web activities, the worksheet and
the answer key. Every question is multiple choice, with the same rules as the unit tests (see mcq.py).
Written for 13-year-olds: short sentences, plain words. Running theme: the school media club's files."""
from mcq import choice, tf

# Activities on this page sit in a drop-down (open on tablet and desktop, closed on phones).
COLLAPSE = True

SMALL = {
    "id": "a1",
    "title": "Activity 1: Bits, nibbles and bytes",
    "intro": "Answer these questions about the smallest units. Choose one answer for each question.",
    "items": [
        choice("What can one bit store?", "A single 0 or 1", ["Any number from 0 to 9", "One whole word", "Eight 0s and 1s"],
               "Bit is short for binary digit, and a binary digit is 0 or 1."),
        choice("How many bits are in a nibble?", "4", ["2", "8", "16"], "A nibble is 4 bits, which is half a byte."),
        choice("Which of these is exactly one byte?", "10010110", ["1001", "100101", "1001011010"],
               "A byte has 8 bits. Count the digits in each answer."),
        choice("How many nibbles are in 3 bytes?", "6", ["3", "12", "24"], "Each byte has 2 nibbles, and 3 × 2 = 6."),
        choice("The media club's short password is stored in 7 bytes. How many bits is that?", "56", ["15", "28", "70"],
               "Each byte has 8 bits, and 7 × 8 = 56."),
        tf("A nibble is bigger than a byte.", False, "A nibble is 4 bits and a byte is 8 bits."),
        choice("Which list goes from smallest to largest?", "Bit, nibble, byte",
               ["Nibble, bit, byte", "Byte, nibble, bit", "Bit, byte, nibble"],
               "1 bit, then 4 bits (a nibble), then 8 bits (a byte)."),
    ],
}

BIG = {
    "id": "a2",
    "title": "Activity 2: Bigger units",
    "intro": "Answer these questions about units above the byte. Choose one answer for each question.",
    "items": [
        choice("How many bytes are in one kibibyte (KiB)?", "1,024", ["8", "1,000", "1,042"],
               "1 KiB is 1,024 bytes. 1,000 bytes is a kilobyte (KB), which is a different unit."),
        choice("Which unit is 1,024 times the size of a mebibyte (MiB)?", "Gibibyte (GiB)",
               ["Kibibyte (KiB)", "Tebibyte (TiB)", "Byte"],
               "The unit straight after the mebibyte is the gibibyte."),
        choice("How many pebibytes (PiB) are in one exbibyte (EiB)?", "1,024", ["8", "1,000", "2,048"],
               "Every step above the byte is 1,024."),
        choice("Which list goes from smallest to largest?", "KiB, MiB, GiB, TiB",
               ["MiB, KiB, GiB, TiB", "KiB, GiB, MiB, TiB", "TiB, GiB, MiB, KiB"],
               "Kibibyte, mebibyte, gibibyte, tebibyte."),
        choice("Why is 1,024 used, and not 1,000?", "1,024 is a power of 2, and computers work in binary",
               ["1,024 is easier to say than 1,000", "1,000 is too big for a computer to store",
                "1,024 is the number of bits in one byte"],
               "Doubling 1 ten times gives 1,024, so 2 to the power of 10 is 1,024."),
        choice("Which of these is the largest amount of data?", "2 TiB", ["900 GiB", "500 MiB", "1,000 KiB"],
               "1 TiB is 1,024 GiB, so 2 TiB is more than 900 GiB. The other two are much smaller."),
        tf("A pebibyte (PiB) is smaller than a tebibyte (TiB).", False, "1 PiB is 1,024 TiB."),
    ],
}

CHANGE = {
    "id": "a3",
    "title": "Activity 3: Changing units",
    "intro": "Help the media club change these sizes from one unit to another. Choose one answer for each question.",
    "calc": True,
    "items": [
        choice("You want to change KiB to MiB. What do you do?", "Divide by 1,024",
               ["Multiply by 1,024", "Divide by 8", "Multiply by 8"],
               "MiB is the bigger unit, so divide. The step is 1,024."),
        choice("A sound clip is 5 MiB. How many KiB is that?", "5,120", ["5,000", "1,029", "40"],
               "KiB is smaller, so multiply: 5 × 1,024 = 5,120."),
        choice("A photo is 6,144 KiB. How many MiB is that?", "6", ["8", "768", "6.144"],
               "MiB is bigger, so divide: 6,144 ÷ 1,024 = 6."),
        choice("A text file is 720 bits. How many bytes is that?", "90", ["180", "5,760", "72"],
               "A byte is bigger than a bit, so divide: 720 ÷ 8 = 90."),
        choice("A logo is stored in 16,384 bits. How many KiB is that?", "2", ["16", "4", "2,048"],
               "16,384 ÷ 8 = 2,048 bytes. Then 2,048 ÷ 1,024 = 2 KiB."),
        choice("A memory stick has 2 GiB free. How many KiB is that?", "2,097,152", ["2,048", "2,000,000", "16,384"],
               "2 × 1,024 = 2,048 MiB. Then 2,048 × 1,024 = 2,097,152 KiB."),
        tf("When you change to a smaller unit, the number gets bigger.", True,
           "You need more of a smaller unit to make the same amount of data."),
    ],
}

ACTIVITIES = [SMALL, BIG, CHANGE]
