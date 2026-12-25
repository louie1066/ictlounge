"""Questions for the Representing Sound lesson (syllabus 1.2.2). One source for the web activities, the worksheet and
the answer key. Every question is multiple choice, with the same rules as the unit tests (see mcq.py).
Written for 13-year-olds: short sentences, plain words. Running theme: the school media club's recordings."""
from mcq import choice, tf

# Activities on this page sit in a drop-down (open on tablet and desktop, closed on phones).
COLLAPSE = True

SAMPLING = {
    "id": "a1",
    "title": "Activity 1: Sampling sound",
    "intro": "Answer these questions about how a computer stores sound. Choose one answer for each question.",
    "items": [
        choice("Why must a sound wave be changed before a computer can store it?",
               "The wave is analogue, but a computer can only store binary",
               ["The wave is digital, but a computer can only store analogue data", "The wave is too loud for the computer",
                "The wave travels too slowly for the computer"],
               "Real sound changes smoothly, so it is analogue. A computer stores only 0s and 1s."),
        choice("What is measured each time a sound wave is sampled?", "The height of the wave",
               ["The length of the recording", "The size of the file", "The number of people talking"],
               "Each sample is the height (amplitude) of the wave at one moment."),
        tf("The gaps of time between samples are all the same.", True,
           "Samples are taken at equal gaps of time."),
        choice("One sample has a height of 6. How is it stored in 4 bits?", "0110", ["1100", "0101", "0111"],
               "6 = 4 + 2, so the 4-bit binary number is 0110."),
        choice("A sample is stored in 4 bits as 1110. What height does it stand for?", "14", ["7", "15", "12"],
               "1110 = 8 + 4 + 2 = 14."),
        choice("The media club plays back its recording. What does the computer use to rebuild the sound wave?",
               "The stored samples, in order",
               ["The original wave, which is kept inside the file", "Only the loudest sample",
                "The text of what was said"],
               "Only the samples are stored. The computer uses them one after another to rebuild the wave."),
        tf("A recording made by sampling is exactly the same as the real sound.", False,
           "Changes between samples are missed and heights are rounded, so the recording is close but not exact."),
    ],
}

SETTINGS = {
    "id": "a2",
    "title": "Activity 2: Sample rate or sample resolution?",
    "intro": "The media club is choosing its recording settings. Choose one answer for each question.",
    "items": [
        choice("What does sample rate mean?", "The number of samples taken in one second",
               ["The number of bits used for each sample", "The number of seconds in the recording",
                "The number of times the recording is played"],
               "Sample rate tells you how often the wave is measured each second."),
        choice("What does sample resolution mean?", "The number of bits used for each sample",
               ["The number of samples taken in one second", "The total number of samples in the file",
                "The height of the loudest sample"],
               "Sample resolution tells you how many bits store each measurement."),
        choice("Which unit is used to measure sample rate?", "Hertz (Hz)", ["Bytes", "Pixels", "Seconds"],
               "1 hertz means one sample every second."),
        choice("The club records at 12,000 Hz. How many samples are taken in 2 seconds?", "24,000",
               ["12,000", "6,000", "12,002"],
               "12,000 samples are taken every second, so 2 seconds gives 12,000 × 2 = 24,000."),
        choice("A recording uses 5 bits for each sample. How many different height levels can it store?", "32",
               ["5", "10", "16"],
               "Each extra bit doubles the number of levels: 2, 4, 8, 16, 32. So 5 bits give 32 levels."),
        choice("A recording needs 64 different height levels. What is the smallest sample resolution that can store them?",
               "6 bits", ["5 bits", "8 bits", "64 bits"],
               "5 bits give only 32 levels. 6 bits give 64 levels, so 6 bits are just enough."),
        tf("With a higher sample rate, the gaps of time between samples are longer.", False,
           "More samples fit into each second, so the gaps between them are shorter."),
    ],
}

EFFECTS = {
    "id": "a3",
    "title": "Activity 3: Accuracy and file size",
    "intro": "Answer these questions about how the settings change a recording. Choose one answer for each question.",
    "items": [
        choice("The club raises the sample rate and changes nothing else. What happens?",
               "The recording is more accurate and the file is bigger",
               ["The recording is more accurate and the file is smaller",
                "The recording is less accurate and the file is bigger",
                "The recording is less accurate and the file is smaller"],
               "More samples follow the wave more closely, but there are more samples to store."),
        choice("Why does a higher sample resolution make a recording more accurate?",
               "Each height is stored closer to its real value",
               ["More samples are taken in each second", "The recording lasts for longer", "The sound is always louder"],
               "More bits give more height levels, so each height needs less rounding."),
        choice("Why does a higher sample resolution make the file bigger?", "Every sample needs more bits",
               ["Every sample needs fewer bits", "The recording has more seconds", "More samples are taken in each second"],
               "The number of samples stays the same, but each one takes up more bits."),
        choice("Four recordings are the same length. Which settings give the smallest file?", "10,000 Hz and 8 bits",
               ["10,000 Hz and 16 bits", "20,000 Hz and 8 bits", "20,000 Hz and 16 bits"],
               "The lowest sample rate and the lowest sample resolution together need the fewest bits."),
        choice("The club wants its recording of the school band to be as close to the real sound as possible. "
               "What should they do?", "Raise both the sample rate and the sample resolution",
               ["Lower both the sample rate and the sample resolution",
                "Raise the sample rate and lower the sample resolution",
                "Lower the sample rate and raise the sample resolution"],
               "Raising both settings gives the most accurate recording. The file will also be bigger."),
        choice("The interview file is too big to send. Which change makes a new recording of the same length smaller?",
               "Use fewer bits for each sample",
               ["Take more samples each second", "Use more bits for each sample", "Speak more loudly"],
               "Fewer bits for each sample means fewer bits in the whole file. The recording will be less accurate."),
        tf("If you halve the sample rate, a recording of the same length has half as many samples.", True,
           "Half as many samples are taken in each second, so the whole recording has half as many."),
    ],
}

ACTIVITIES = [SAMPLING, SETTINGS, EFFECTS]

# Numbers used in the books' sound sections (Hodder 1.2.2; Cambridge pp. 23-25). The lesson's sample heights and
# the values asked about above avoid them; 44,100 Hz and 16 bits appear only as the real CD standard.
BOOK_HEIGHTS = [9]
OWN_HEIGHTS = [6, 14]
assert not set(BOOK_HEIGHTS) & set(OWN_HEIGHTS), "own example repeats a book example"
