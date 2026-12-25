"""Questions for the Calculating File Sizes lesson (syllabus 1.3.2). One source for the web activities, the worksheet and
the answer key. Every question is multiple choice, with the same rules as the unit tests (see mcq.py).
Written for 13-year-olds: short sentences, plain words. Running theme: the school media club's files."""
from mcq import choice, tf

# Activities on this page sit in a drop-down (open on tablet and desktop, closed on phones).
COLLAPSE = True

IMAGE = {
    "id": "a1",
    "title": "Activity 1: Image file size",
    "intro": "Answer these questions about the size of image files. Choose one answer for each question.",
    "calc": True,
    "items": [
        choice("Which sum gives the size of an image in bits?", "Width × height × colour depth",
               ["Width + height + colour depth", "Width × height ÷ colour depth", "Width × colour depth"],
               "Width × height gives the number of pixels. Each pixel then needs its own colour bits."),
        choice("An image is 10 pixels wide and 20 pixels high. Its colour depth is 4 bits. How big is it in bits?", "800",
               ["34", "200", "100"], "There are 10 × 20 = 200 pixels, and 200 × 4 = 800 bits."),
        choice("The club's logo is 64 × 64 pixels with a colour depth of 1 bit. How big is it in bits?", "4,096",
               ["128", "512", "8,192"], "There are 64 × 64 = 4,096 pixels, and each one needs 1 bit."),
        choice("An icon is 32 × 16 pixels with a colour depth of 8 bits. How big is it in bytes?", "512",
               ["64", "1,024", "4,096"], "32 × 16 × 8 = 4,096 bits. Divide by 8 to change bits to bytes: 512."),
        choice("The colour depth of a photo goes up from 8 bits to 16 bits. The resolution stays the same. "
               "What happens to the file size?", "It doubles",
               ["It halves", "It stays the same", "It gets 8 times bigger"],
               "Each pixel now needs twice as many bits, so the whole file is twice as big."),
        choice("A photo is made twice as wide and twice as high, with the same colour depth. "
               "How many times bigger is the file?", "4 times", ["2 times", "8 times", "16 times"],
               "Twice the width and twice the height gives 2 × 2 = 4 times as many pixels."),
        tf("You need to know the colour depth to work out the size of an image file.", True,
           "Without it, you know how many pixels there are, but not how many bits each one uses."),
    ],
}

SOUND = {
    "id": "a2",
    "title": "Activity 2: Sound file size",
    "intro": "Answer these questions about the size of sound files. Choose one answer for each question.",
    "calc": True,
    "items": [
        choice("Which sum gives the size of a sound file in bits?", "Sample rate × sample resolution × length",
               ["Sample rate + sample resolution + length", "Sample rate × length",
                "Sample rate ÷ sample resolution × length"],
               "Samples each second, times the bits in each sample, times the number of seconds."),
        choice("Which unit must the length of the sound be in?", "Seconds", ["Minutes", "Hours", "Hertz"],
               "The sample rate counts samples in one second, so the length must be in seconds too."),
        choice("A club interview lasts 3 minutes. Which number do you use for the length?", "180", ["3", "30", "300"],
               "There are 60 seconds in a minute, and 3 × 60 = 180."),
        choice("A sound has a sample rate of 1,000 Hz and a sample resolution of 8 bits. It lasts 5 seconds. "
               "How big is it in bits?", "40,000", ["1,013", "5,000", "8,000"], "1,000 × 8 × 5 = 40,000 bits."),
        choice("A sound has a sample rate of 4,000 Hz and a sample resolution of 16 bits. It lasts 10 seconds. "
               "How big is it in bytes?", "80,000", ["40,000", "640,000", "5,120,000"],
               "4,000 × 16 × 10 = 640,000 bits. Divide by 8 to change bits to bytes: 80,000."),
        choice("A sound has a sample rate of 8,000 Hz and a sample resolution of 8 bits. It lasts 2 minutes. "
               "How big is it in bits?", "7,680,000", ["128,000", "960,000", "3,840,000"],
               "2 minutes is 120 seconds, and 8,000 × 8 × 120 = 7,680,000 bits."),
        tf("If you cut the sample rate in half, the file size stays the same.", False,
           "Half as many samples means half as many bits, so the file is half the size."),
    ],
}

UNITS = {
    "id": "a3",
    "title": "Activity 3: Giving the answer in the right unit",
    "intro": "Look carefully at the unit each question asks for. Choose one answer for each question.",
    "calc": True,
    "items": [
        choice("You have a file size in bits. What do you do first to change it to KiB?", "Divide by 8",
               ["Divide by 1,024", "Multiply by 8", "Multiply by 1,024"],
               "Change bits to bytes first by dividing by 8. Then divide by 1,024 to get KiB."),
        choice("A picture is 512 × 256 pixels with a colour depth of 8 bits. How big is it in KiB?", "128",
               ["16", "1,024", "131,072"],
               "8 bits is 1 byte, so it is 512 × 256 = 131,072 bytes. Then 131,072 ÷ 1,024 = 128."),
        choice("A photo is 1,024 × 1,024 pixels with a colour depth of 32 bits. How big is it in MiB?", "4",
               ["8", "32", "4,096"],
               "32 bits is 4 bytes for each pixel. Dividing by 1,024 twice cancels 1,024 × 1,024, which leaves 4."),
        choice("A sound has a sample rate of 16,000 Hz and a sample resolution of 16 bits. It lasts 8 seconds. "
               "How big is it in KiB?", "250", ["256", "2,000", "256,000"],
               "16,000 × 16 × 8 = 2,048,000 bits, which is 256,000 bytes. Then 256,000 ÷ 1,024 = 250."),
        choice("A photo is 1,024 × 512 pixels with a colour depth of 24 bits. You need its size in bytes, without a "
               "calculator. What is a good first step?", "Divide 24 by 8 to get 3 bytes for each pixel",
               ["Change 1,024 to 1,000 to make it easier", "Add 1,024 and 512 to get the number of pixels",
                "Multiply 24 by 8 to get 192 bytes for each pixel"],
               "Dividing early keeps the numbers small, and the answer is still exact."),
        choice("A sound has a sample rate of 8,192 Hz and a sample resolution of 8 bits. It lasts 64 seconds. "
               "How big is it in KiB?", "512", ["64", "524", "4,096"],
               "8 bits is 1 byte, and 8,192 ÷ 1,024 = 8. So the size is 8 × 64 = 512 KiB."),
        tf("To change bytes to MiB, you divide by 1,024 twice.", True,
           "The first division gives KiB and the second gives MiB."),
    ],
}

FIT = {
    "id": "a4",
    "title": "Activity 4: How many files will fit?",
    "intro": "Help the media club plan its storage. Choose one answer for each question.",
    "calc": True,
    "items": [
        choice("A memory stick is measured in GiB and a photo is measured in MiB. What must you do before you divide?",
               "Change them to the same unit",
               ["Round both numbers up", "Multiply the two numbers", "Change the photo size to pixels"],
               "You can only compare two sizes when they use the same unit."),
        choice("How many 4 MiB photos fit on a 1 GiB memory stick?", "256", ["250", "1,020", "4,096"],
               "1 GiB is 1,024 MiB, and 1,024 ÷ 4 = 256."),
        choice("Each sound file is 10 MiB. How many fit on a 1 GiB memory stick?", "102", ["100", "103", "10,240"],
               "1,024 ÷ 10 = 102.4. Round down, because part of a file is no use."),
        choice("You divide the storage size by the file size and get 57.8. How many whole files fit?", "57",
               ["57.8", "58", "60"], "There is not enough space for the 58th file, so round down."),
        choice("A photo is 512 × 512 pixels with a colour depth of 16 bits. How many fit in 64 MiB of storage?", "128",
               ["16", "64", "256"],
               "One photo is 512 × 512 × 2 = 524,288 bytes, which is 512 KiB. 64 MiB is 65,536 KiB, and "
               "65,536 ÷ 512 = 128."),
        choice("A sound clip has a sample rate of 8,192 Hz and a sample resolution of 16 bits. It lasts 1 minute. "
               "How many clips fit in 30 MiB of storage?", "32", ["4", "31", "64"],
               "One clip is 8,192 × 2 × 60 = 983,040 bytes, which is 960 KiB. 30 MiB is 30,720 KiB, and "
               "30,720 ÷ 960 = 32."),
        tf("If the answer to your sum is 99.9, you can store 100 whole files.", False,
           "Always round down. Only 99 whole files fit."),
    ],
}

ACTIVITIES = [IMAGE, SOUND, UNITS, FIT]
