"""Questions for the Character Sets (ASCII and Unicode) lesson. One source for the web activities, the worksheet
and the answer key. Every question is multiple choice, with the same rules as the unit tests (see mcq.py).
Written for 13-year-olds: short sentences, plain words. Running theme: the school media club's photo captions."""
from mcq import choice, tf, spaced

# Activities on this page sit in a drop-down (open on tablet and desktop, closed on phones).
COLLAPSE = True


def code(ch):
    return ord(ch)


def bits(ch):
    return spaced(format(ord(ch), "08b"))


QUICK = {
    "id": "a1",
    "title": "Activity 1: Quick check",
    "intro": "Answer these questions about character sets and ASCII. Choose one answer for each question.",
    "items": [
        choice("What is a character set?", "A list that gives each character its own binary code",
               ["A list of the fonts a computer can use", "The set of keys on a keyboard",
                "A set of rules for adding binary numbers"],
               "A character set matches every character (letter, digit, punctuation mark or symbol) to a code. "
               "The code is stored in binary."),
        choice("How many bits does standard ASCII use for each character?", "7", ["8", "16", "4"],
               "Standard ASCII uses 7 bits. Extended ASCII uses 8 bits."),
        choice("How many different characters can standard ASCII represent?", "128", ["127", "256", "64"],
               "7 bits give 2⁷ = 128 different codes, numbered 0 to 127."),
        choice("Extended ASCII uses 8 bits for each character. How many different codes does this give?", "256",
               ["255", "128", "512"],
               "8 bits give 2⁸ = 256 codes, numbered 0 to 255. That is 128 more than standard ASCII."),
        tf("ASCII codes 0 to 31 are control codes. They give instructions, such as starting a new line, "
           "instead of showing a character.", True,
           "Control codes are not printed on the screen. The characters you can see start at code 32, the space."),
        choice(f"In ASCII, the code for M is {code('M')}. What is the code for m?", str(code("m")),
               [str(code("M") - 32), str(code("M") + 1), str(code("m") - 1)],
               f"A small letter's code is always 32 more than its capital: {code('M')} + 32 = {code('m')}."),
        choice("A photo caption says \"Year 9\". The code for the character 0 is 48. "
               "What code stores the character 9?", str(code("9")), ["9", str(code("9") - 1), str(code("9") + 1)],
               f"The digits are in order, starting at 48 for 0. So 9 is 48 + 9 = {code('9')}. "
               "It is stored as a character, not as the number 9."),
        tf("A computer can do sums with numbers that are stored as text characters, without changing them first.",
           False,
           "Digits stored as text are just character codes. The character 7 is stored as 55, so it must be "
           "turned into a number before the computer can do sums with it."),
    ],
}

TABLE_HINT = ("Use these facts: A = 65, a = 97, 0 = 48 and the space = 32. "
              "The letters are in alphabetical order, so B = 66, C = 67, and so on.")

USE_TABLE = {
    "id": "a2",
    "title": "Activity 2: Using ASCII codes",
    "intro": "The media club types captions for the school website. Work out each ASCII code, then choose the "
             "correct answer. " + TABLE_HINT,
    "items": [
        choice("What is the ASCII code for the capital letter D?", str(code("D")),
               [str(code("D") - 1), str(code("d")), str(code("D") + 1)],
               f"A = 65, so count on three letters: B = 66, C = 67, D = {code('D')}."),
        choice("What is the ASCII code for the small letter k?", str(code("k")),
               [str(code("K")), str(code("k") - 1), str(code("k") + 1)],
               f"k is the 11th letter, so it is 10 more than a: 97 + 10 = {code('k')}. "
               f"(Capital K is {code('K')}.)"),
        choice("Which character has the ASCII code 84?", "T", ["S", "U", "t"],
               "84 − 65 = 19, so it is 19 letters after A. That is T. Small t would be 84 + 32 = 116."),
        choice("Which character has the ASCII code 115?", "s", ["S", "r", "t"],
               "115 − 97 = 18, so it is 18 letters after a. That is s."),
        choice("Which word is stored as the ASCII codes 87 73 78?", "WIN", ["win", "VIN", "WIM"],
               "87 = W, 73 = I and 78 = N. All three are capitals, because they are between 65 and 90."),
        choice("What is the 8-bit binary code for the capital letter C?", bits("C"),
               [bits("c"), bits("B"), spaced(format(code("C"), "08b")[::-1])],
               f"C = {code('C')} = 64 + 2 + 1, so the binary is {bits('C')}."),
        choice("Which binary code stores the small letter e?", bits("e"),
               [bits("E"), bits("f"), spaced(format(code("e"), "08b")[::-1])],
               f"e = 97 + 4 = {code('e')} = 64 + 32 + 4 + 1, so the binary is {bits('e')}."),
        choice("The caption \"Go Team!\" is saved in extended ASCII. How many bytes does it use?", "8",
               ["7", "64", "9"],
               "There are 8 characters: G, o, the space, T, e, a, m and !. Each one uses 1 byte. "
               "Remember that the space is a character too."),
    ],
}

UNICODE = {
    "id": "a3",
    "title": "Activity 3: ASCII or Unicode?",
    "intro": "Answer these questions about ASCII and Unicode. Choose one answer for each question.",
    "items": [
        choice("Why was Unicode created?", "ASCII did not have enough codes for all the world's languages",
               ["ASCII was too slow for modern computers", "ASCII could not store capital letters",
                "ASCII used too many bits for each character"],
               "ASCII has only 128 (or 256) codes. Languages such as Chinese have thousands of characters, "
               "so a much bigger character set was needed."),
        tf("The first 128 codes in Unicode are the same as the ASCII codes.", True,
           "Unicode starts with the ASCII characters, so ASCII text still works in Unicode."),
        choice("The media club wants captions in English, Arabic and Chinese, with a 🏆 emoji. "
               "Which character set should they use?", "Unicode",
               ["Standard ASCII", "Extended ASCII", "Either one, as they hold the same characters"],
               "Only Unicode has codes for Arabic and Chinese characters and for emojis."),
        choice("Which sentence about Unicode is correct?",
               "It can represent more characters than ASCII, but it needs more bits per character",
               ["It needs fewer bits per character than ASCII", "It can only represent English characters",
                "It can represent exactly 256 characters"],
               "Unicode has codes for far more characters, but each character can need up to 32 bits. "
               "ASCII uses 8 bits or fewer."),
        tf("The same message always takes up less storage space in Unicode than in ASCII.", False,
           "Unicode can use more bits for each character than ASCII, so the same text can take up more space."),
        choice("What is the largest number of bits that Unicode can use for one character?", "32",
               ["8", "64", "128"],
               "Unicode can use up to 32 bits (4 bytes) for one character. ASCII uses 7 or 8 bits."),
        choice("About how many characters does Unicode have codes for today?", "Over 150,000",
               ["128", "256", "About 1,000"],
               "Unicode has codes for over 150,000 characters from almost every language, plus symbols and emojis. "
               "128 is standard ASCII and 256 is extended ASCII."),
    ],
}

ACTIVITIES = [QUICK, USE_TABLE, UNICODE]

# Characters used in the books' examples (Hodder 1.2.1 a/A, y/Y; Cambridge p. 21 A = 01000001 and its decoding
# message). The lesson's own examples (G, o, !, M, D, k, T, s, WIN, C, e, Go Team!) avoid them, except the
# approved blue card about A = 65 and a = 97.
BOOK_EXAMPLES = ["a", "A", "y", "Y"]
OWN = ["G", "o", "!", "M", "m", "D", "k", "T", "s", "W", "I", "N", "C", "e"]
assert not set(OWN) & set(BOOK_EXAMPLES[2:]), "own example repeats a book example"
