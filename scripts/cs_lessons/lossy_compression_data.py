"""Questions for the Compression and Lossy Compression lesson (syllabus 1.3.3 and 1.3.4, lossy part). One source for the
web activities, the worksheet and the answer key. Every question is multiple choice, with the same rules as the unit tests
(see mcq.py). Written for 13-year-olds: short sentences, plain words. Running theme: the school media club's files."""
from mcq import choice, tf

# Activities on this page sit in a drop-down (open on tablet and desktop, closed on phones).
COLLAPSE = True

WHY = {
    "id": "a1",
    "title": "Activity 1: Why compress files?",
    "intro": "Answer these questions about the reasons for compression. Choose one answer for each question.",
    "items": [
        choice("What does compression do to a file?", "It makes the file smaller",
               ["It makes the file safer", "It makes the file larger", "It makes a second copy of the file"],
               "The purpose of compression is to reduce the size of a file."),
        choice("The club compresses its photos before saving them on a memory stick. What is the benefit?",
               "More photos fit on the stick",
               ["The photos have more pixels", "The stick can hold more GiB", "The photos have more colours"],
               "Each photo needs less storage space, so there is space for more of them."),
        choice("What does bandwidth mean?", "The amount of data a connection can carry each second",
               ["The amount of data a memory stick can hold", "The number of bits used for each pixel",
                "The distance between two computers"],
               "Bandwidth is about sending data, not storing it."),
        choice("Two files are sent over the same connection. One is 20 MiB and the other is 5 MiB. Which arrives first "
               "if each is sent on its own?", "The 5 MiB file, because there is less data to send",
               ["The 20 MiB file, because bigger files move faster", "Neither, because the connection is the same",
                "The 20 MiB file, because it uses less bandwidth"],
               "The connection carries the same amount each second, so less data takes less time."),
        choice("Which of these is not a benefit of compression?", "The quality of the file gets better",
               ["The file takes less time to send", "The file needs less storage space", "The file uses less bandwidth"],
               "Compression never adds quality. It only makes the file smaller."),
        tf("A compressed file uses less bandwidth when it is sent.", True, "There are fewer bits to send."),
        choice("Many students watch the club's videos at the same time and the school network slows down. "
               "How would compressing the videos help?", "Each video would use less of the bandwidth",
               ["The network would get more bandwidth", "Each video would have more data in it",
                "The videos would no longer need a network"],
               "The network stays the same, but smaller files leave more of it free."),
    ],
}

LOSSY = {
    "id": "a2",
    "title": "Activity 2: Lossy compression",
    "intro": "Answer these questions about how lossy compression works. Choose one answer for each question.",
    "items": [
        choice("How does lossy compression make a file smaller?", "It removes some of the data permanently",
               ["It hides some of the data until later", "It moves some of the data to another file",
                "It changes the file's name to a shorter one"],
               "The word 'lossy' tells you that some data is lost."),
        choice("The club compresses a photo with lossy compression and deletes the original. Can it get the original "
               "photo back?", "No, because the removed data is gone",
               ["Yes, by opening the photo again", "Yes, by copying it to a bigger memory stick",
                "Yes, by raising the resolution again"],
               "Lossy compression is permanent. The missing data was not kept anywhere."),
        tf("After lossy compression, the file has exactly the same data as before.", False,
           "Some of the data has been removed, so the two files are different."),
        choice("What does 'permanently' mean in lossy compression?", "The change cannot be undone",
               ["The file can never be deleted", "The file can never be opened", "The change happens every day"],
               "Once the data is removed, there is no way to put it back."),
        choice("The club may want to print its best photo as a large poster later. What should it do before using lossy "
               "compression?", "Keep a copy of the original photo",
               ["Delete the original photo", "Give the photo a longer name", "Compress the photo twice"],
               "The compressed photo has less detail, so the club still needs the original."),
        choice("What usually happens to the quality of a file after lossy compression?", "It goes down",
               ["It goes up", "It stays exactly the same", "It goes down, then comes back"],
               "Data has been removed, so some detail is missing."),
        tf("Lossy compression makes a file smaller.", True, "Removing data leaves fewer bits to store."),
    ],
}

REMOVED = {
    "id": "a3",
    "title": "Activity 3: What gets removed?",
    "intro": "Answer these questions about images and sounds. Choose one answer for each question.",
    "calc": True,
    "items": [
        choice("Which two things can lossy compression lower in an image?", "Resolution and colour depth",
               ["Sample rate and resolution", "Colour depth and length", "Sample rate and sample resolution"],
               "Resolution is the number of pixels. Colour depth is the number of bits for each colour."),
        choice("Which two things can lossy compression lower in a sound file?", "Sample rate and sample resolution",
               ["Colour depth and sample rate", "Resolution and colour depth", "Width and height"],
               "Fewer samples each second, or fewer bits for each sample, means less data."),
        choice("After lossy compression, a photo looks blocky. What was most likely lowered?", "The resolution",
               ["The colour depth", "The sample rate", "The bandwidth"],
               "With fewer pixels, each one covers a bigger part of the picture, so you can see the squares."),
        choice("The colour depth of an image is lowered from 8 bits to 4 bits. How many colours can it use now?", "16",
               ["4", "8", "128"], "With 4 bits there are 2 × 2 × 2 × 2 = 16 different codes, so 16 colours."),
        choice("An image is 12 MiB. Its colour depth is lowered from 24 bits to 8 bits and nothing else changes. "
               "How big is it now?", "4 MiB", ["3 MiB", "6 MiB", "8 MiB"],
               "8 bits is one third of 24 bits, and 12 ÷ 3 = 4."),
        choice("A sound file is 800 KiB. Its sample rate is cut in half and nothing else changes. How big is it now?",
               "400 KiB", ["200 KiB", "798 KiB", "1,600 KiB"],
               "Half as many samples means half as much data, and 800 ÷ 2 = 400."),
        tf("Lowering the sample rate makes a recording more accurate.", False,
           "Fewer samples are taken each second, so the recording is less accurate."),
    ],
}

USE = {
    "id": "a4",
    "title": "Activity 4: When should you use lossy?",
    "intro": "Help the media club decide when lossy compression is a good choice. Choose one answer for each question.",
    "items": [
        choice("Which file is a good choice for lossy compression?", "A photo for the club's web page",
               ["A program the club has written", "A list of members' phone numbers", "A story typed as text"],
               "A web page photo can lose a little detail and still look good."),
        choice("Why is lossy compression a bad choice for a text file?", "Some characters could be lost or changed",
               ["Text files have too many pixels", "Text files have no size", "Text files can't be sent over a network"],
               "Every character matters in text, so none of the data can be removed."),
        choice("What could happen if a program file lost some of its data?", "The program might not work",
               ["The program would run faster", "The program would look blurry", "The program would get larger"],
               "A program needs every instruction. If any are missing or changed, it can fail."),
        tf("Lossy compression is a good way to store a password list.", False,
           "One missing or changed character would make a password useless."),
        choice("Photos on a website are often compressed with lossy compression. What is the main reason?",
               "The page loads faster and the photos still look good",
               ["The photos get more detail than before", "The photos can be changed back to the originals",
                "The photos become safer to share"],
               "Smaller files take less time to send, and most visitors won't notice the lost detail."),
        choice("The club records a podcast. It needs a small file, and a small drop in sound quality is fine. "
               "What should it do?", "Use lossy compression",
               ["Raise the sample rate", "Raise the sample resolution", "Make the podcast longer"],
               "Quality can drop a little here, so lossy compression is a good fit. The other choices make the file bigger."),
        choice("Which question should you ask before using lossy compression?", "Does it matter if some data is lost?",
               ["Is the file name short enough?", "Is the file older than a year?", "Does the file have a title?"],
               "If every bit of data matters, lossy compression is the wrong choice."),
    ],
}

ACTIVITIES = [WHY, LOSSY, REMOVED, USE]
