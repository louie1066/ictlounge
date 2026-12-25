"""Questions for the Lossless Compression and RLE lesson (syllabus 1.3.4, lossless part). One source for the web
activities, the worksheet and the answer key. Every question is multiple choice, with the same rules as the unit tests
(see mcq.py). Written for 13-year-olds: short sentences, plain words. Running theme: the school media club's files.
Every RLE answer is worked out or checked by rle(), so a changed question can't keep an old answer."""
from itertools import groupby
from mcq import choice, tf

# Activities on this page sit in a drop-down (open on tablet and desktop, closed on phones).
COLLAPSE = True

# The media club's play icon, row by row (W = white, B = black). Same picture as js/rle.js.
PLAY = "WWWWWWWW" "WBBWWWWW" "WBBBBWWW" "WBBBBBBW" "WBBBBBBW" "WBBBBWWW" "WBBWWWWW" "WWWWWWWW"


def rle(s):
    return [(len(list(g)), ch) for ch, g in groupby(s)]


def code(s):
    return " ".join(f"{n}{ch}" for n, ch in rle(s))


def size(s):
    """Bytes after RLE: 1 for the number and 1 for the item in each run."""
    return 2 * len(rle(s))


assert len(PLAY) == 64 and size(PLAY) == 26
assert code("RRRRRYYYBBBB") == "5R 3Y 4B" and size("AAAAAAAAAACCCCCDDDDD") == 6
assert code("WWWWWBBW") == "5W 2B 1W" and size("KLMNP") == 10

LOSSLESS = {
    "id": "a1",
    "title": "Activity 1: Lossless compression",
    "intro": "Answer these questions about lossless compression. Choose one answer for each question.",
    "items": [
        choice("What does lossless compression do?", "It makes a file smaller and no data is lost permanently",
               ["It makes a file smaller by removing detail", "It makes a file larger and adds more detail",
                "It keeps a file the same size and hides its data"],
               "'Lossless' means that nothing is lost."),
        choice("The club compresses a script with lossless compression. A member then opens it and restores the "
               "original. What does the member see?", "Exactly the same script as before",
               ["The script with a few words missing", "A shorter version of the script", "The script with new words added"],
               "All the data can be brought back, so every word is there."),
        tf("A file can be restored exactly after lossless compression.", True, "No data is lost permanently."),
        choice("What is the main difference between lossless and lossy compression?",
               "Lossless keeps all the data, but lossy removes some",
               ["Lossy keeps all the data, but lossless removes some", "Lossless is for images, but lossy is for text",
                "Lossless makes files bigger, but lossy makes them smaller"],
               "Data removed by lossy compression can't be brought back."),
        choice("Which of these is a type of lossless compression?", "Run-length encoding",
               ["Lowering the colour depth", "Lowering the resolution", "Lowering the sample rate"],
               "The other three remove data, so they are lossy."),
        tf("Lossless compression lowers the resolution of an image.", False,
           "Lowering the resolution removes pixels, so that is lossy compression."),
        choice("Why might the club use lossless compression on a file before sending it?",
               "It takes less time to send and no data is lost",
               ["It takes more time to send but looks better", "It uses more bandwidth and is safer",
                "It gets more pixels while it is being sent"],
               "The file is smaller, and the original can still be restored."),
    ],
}

RLE = {
    "id": "a2",
    "title": "Activity 2: Run-length encoding",
    "intro": "Use RLE on these lines of text. Each character is 1 byte. After RLE, each number and each character is 1 byte.",
    "calc": True,
    "items": [
        choice("What is a run?", "The same item repeated several times in a row",
               ["A list of items that are all different", "The number of bytes in a whole file", "An item that is used only once in a file"],
               "In AAAA, the letter A is repeated four times in a row."),
        choice("Which two values does RLE store for each run?", "How many times the item repeats, and what the item is",
               ["What the item is, and the name of the file", "How many files there are, and how big they are",
                "Where the run starts, and where it ends"],
               "For example, 5R means that R is repeated 5 times."),
        choice("What is the RLE code for this text?", code("RRRRRYYYBBBB"), ["3R 5Y 4B", "5R 4Y 3B", "R5R Y3Y B4B"],
               "There are 5 Rs, then 3 Ys, then 4 Bs.", code="RRRRRYYYBBBB"),
        choice("Which text does this RLE code make?", "PPNNNNS", ["PPNNNS", "PPPPNNS", "PNSPNSN"],
               "2 Ps, then 4 Ns, then 1 S.", code="2P 4N 1S"),
        choice("How many bytes does this text need after RLE?", size("AAAAAAAAAACCCCCDDDDD"), [3, 10, 20],
               "There are 3 runs and each run needs 2 bytes, so 3 × 2 = 6.", code="AAAAAAAAAACCCCCDDDDD"),
        choice("How many runs are in this text?", len(rle("EEEFFEEEE")), [2, 6, 9],
               "EEE, FF and EEEE. The Fs split the Es into two separate runs.", code="EEEFFEEEE"),
        choice("The ASCII code for H is 72. How does RLE store HHHHH with ASCII codes?", "5 72", ["72 5 5", "5 5 72", "72 72"],
               "The number of repeats comes first, then the code of the character."),
    ],
}

IMAGES = {
    "id": "a3",
    "title": "Activity 3: RLE with images",
    "intro": "Use RLE on these pixels. W is white, B is black and R is red. Each pixel is 1 byte. After RLE, each number and each colour is 1 byte.",
    "calc": True,
    "items": [
        choice("What is a run in an image?", "Pixels of the same colour next to each other in a row",
               ["All the pixels in the whole image", "Two pixels with different colours", "The number of colours in the image"],
               "RLE counts the pixels until the colour changes."),
        choice("What is the RLE code for this row of pixels?", code("WWWWWBBW"), ["6W 2B", "5W 3B", "5W 2B"],
               "5 white, then 2 black, then 1 white. The last pixel is a new run.", code="WWWWWBBW"),
        choice("Which row of 8 pixels does this RLE code make?", "WRRRRRWW", ["WWRRRRRW", "WRRRRWWW", "RWWWWWRR"],
               "1 white, then 5 red, then 2 white.", code="1W 5R 2W"),
        choice("Why is the resolution of the image stored too?", "So the computer knows where each row ends",
               ["So the computer can add more colours", "So the image can lose some detail", "So the file can have a longer name"],
               "The runs alone don't say how wide the image is."),
        choice("An 8 × 8 image has 10 runs. How many bytes smaller is it after RLE? Do not count the stored resolution.",
               64 - 20, [20, 54, 64], "The original is 64 bytes. RLE needs 10 × 2 = 20 bytes, and 64 − 20 = 44."),
        choice("An 8 × 8 image is all white. The runs carry on from one row to the next. What is its RLE code?", "64W",
               ["8W", "16W", "1W"], "There are 8 × 8 = 64 white pixels and the colour never changes, so there is one run."),
        tf("An image looks worse after it is compressed with RLE.", False,
           "RLE is lossless. Every pixel comes back in the same place and the same colour."),
    ],
}

USE = {
    "id": "a4",
    "title": "Activity 4: Choosing the right compression",
    "intro": "Help the media club choose. Choose one answer for each question.",
    "items": [
        choice("Which image is RLE likely to compress best?", "A logo with large areas of one colour",
               ["A photo of a crowd", "A photo of leaves on a tree", "A pattern where every pixel is a new colour"],
               "Large areas of one colour have long runs."),
        choice("Which text gets bigger with RLE?", "KLMNP", ["KKKKKKKK", "KKKKLLLL", "KKKKKLLL"],
               "It has no repeats. It is 5 bytes, but 1K 1L 1M 1N 1P is 10 bytes."),
        tf("RLE always makes a file smaller.", False, "If there are few repeats, the file can get bigger."),
        choice("The club wants to send a program to another school. Which compression should it use?",
               "Lossless, because every instruction must be kept",
               ["Lossy, because a few instructions can be removed", "Lossy, because it makes programs run better",
                "Lossless, because it removes the most data"],
               "If any data is missing, the program might not work."),
        choice("The club wants the smallest possible photo for its web page. A little less detail is fine. What should it use?",
               "Lossy compression", ["Lossless compression", "A higher resolution", "A higher colour depth"],
               "Lossy compression usually makes a smaller file, and the lost detail doesn't matter here."),
        choice("What is a drawback of lossless compression?", "The file is usually bigger than with lossy compression",
               ["Some of the data is lost permanently", "The original file can't be restored", "It can't be used on text files"],
               "It has to keep all the data, so it often can't save as much space."),
        choice("Which file should be compressed with lossless compression?", "A spreadsheet of the club's money",
               ["A background photo for a web page", "A small preview of a long video", "A quick sound clip where quality doesn't matter"],
               "One lost or changed number would make the spreadsheet wrong."),
    ],
}

ACTIVITIES = [LOSSLESS, RLE, IMAGES, USE]
