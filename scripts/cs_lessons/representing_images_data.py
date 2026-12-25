"""Questions for the Representing Images lesson (syllabus 1.2.3). One source for the web activities, the worksheet and
the answer key. Every question is multiple choice, with the same rules as the unit tests (see mcq.py).
Written for 13-year-olds: short sentences, plain words. Running theme: the school media club's pictures."""
from mcq import choice, tf

# Activities on this page sit in a drop-down (open on tablet and desktop, closed on phones).
COLLAPSE = True

PIXELS = {
    "id": "a1",
    "title": "Activity 1: Pixels and bits",
    "intro": "Answer these questions about how a computer stores a picture. Choose one answer for each question.",
    "items": [
        choice("What is a pixel?", "One tiny square of colour in an image",
               ["One row of colours in an image", "A file that holds a picture", "A tool used to draw shapes"],
               "Pixel is short for picture element. Many pixels together make the image."),
        choice("How are the pixels in a bitmap image arranged?", "In rows and columns",
               ["In one long curved line", "In circles around the middle", "In any order, with gaps between them"],
               "The pixels form a grid of rows and columns."),
        tf("A computer stores a binary code for the colour of each pixel.", True,
           "Every colour has its own binary code, and there is one code for each pixel."),
        choice("In a black and white image, 1 is black and 0 is white. A row is stored as 11000011. What does it look like?",
               "2 black, 4 white, 2 black",
               ["2 white, 4 black, 2 white", "4 black, 4 white", "3 black, 2 white, 3 black"],
               "Read the bits in order: 11 is two black, 0000 is four white, 11 is two black."),
        choice("Using 1 for black and 0 for white, which code matches this row: white, black, black, white?",
               "0110", ["1001", "0101", "1100"],
               "White is 0 and black is 1, so the row is 0, 1, 1, 0."),
        choice("A black and white image uses 1 bit for each pixel. It is 10 pixels wide and 4 pixels high. "
               "How many bits store its colours?", "40", ["14", "20", "80"],
               "10 × 4 = 40 pixels, and each pixel needs 1 bit."),
        tf("A computer stores a picture as one smooth shape, with no separate parts.", False,
           "A bitmap image is made of separate pixels, each with its own code."),
    ],
}

SETTINGS = {
    "id": "a2",
    "title": "Activity 2: Resolution and colour depth",
    "intro": "The media club is choosing settings for its pictures. Choose one answer for each question.",
    "items": [
        choice("What does the resolution of an image tell you?", "The number of pixels in the image",
               ["The number of bits used for each colour", "The number of colours in the image",
                "The number of times the image is opened"],
               "Resolution is about how many pixels make up the picture."),
        choice("What does colour depth mean?", "The number of bits used to represent each colour",
               ["The number of pixels across the image", "How dark the darkest pixel is",
                "The total size of the image file"],
               "Colour depth is measured in bits."),
        choice("A logo is 20 pixels wide and 30 pixels high. How many pixels does it have?", "600", ["50", "100", "6,000"],
               "Multiply width by height: 20 × 30 = 600."),
        choice("A picture uses a colour depth of 3 bits. How many colours can it use?", "8", ["3", "6", "16"],
               "2 × 2 × 2 = 8."),
        choice("A poster design needs 16 colours. What is the smallest colour depth that can store them?", "4 bits",
               ["2 bits", "8 bits", "16 bits"],
               "4 bits give 16 colours. 3 bits give only 8."),
        choice("The colour depth goes up from 5 bits to 6 bits. What happens to the number of colours available?",
               "It doubles", ["It goes up by 1", "It goes up by 2", "It stays the same"],
               "Each extra bit doubles the number: 32 colours become 64."),
        tf("A picture that is 100 × 100 pixels has a higher resolution than one that is 200 × 200 pixels.", False,
           "100 × 100 is 10,000 pixels, but 200 × 200 is 40,000 pixels."),
    ],
}

QUALITY = {
    "id": "a3",
    "title": "Activity 3: Quality and file size",
    "intro": "Answer these questions about how the settings change an image. Choose one answer for each question.",
    "items": [
        choice("The club raises the resolution of a photo it is about to take. What happens?",
               "The quality is better and the file is bigger",
               ["The quality is better and the file is smaller", "The quality is worse and the file is bigger",
                "The quality and the file size stay the same"],
               "More pixels show more detail, but there is more data to store."),
        choice("Why does a greater colour depth make a file bigger?", "Each pixel needs more bits",
               ["The image gets more pixels", "The picture is shown on a larger screen", "The file name gets longer"],
               "The number of pixels is the same, but each one needs more bits."),
        choice("Which of these images, all with the same colour depth, has the largest file?", "1,000 × 800 pixels",
               ["800 × 600 pixels", "500 × 500 pixels", "900 × 400 pixels"],
               "1,000 × 800 gives 800,000 pixels, the most of the four."),
        choice("A photo takes too long to load on the club's web page. Which change would help?",
               "Lower the resolution",
               ["Raise the resolution", "Raise the colour depth", "Make the screen brighter"],
               "Fewer pixels means a smaller file, which downloads faster."),
        choice("A picture of a sunset is saved with only 4 colours. What are you most likely to see?",
               "Flat blocks of colour instead of soft shading",
               ["More detail in the sky", "A larger number of pixels", "A much bigger file"],
               "With few colours, many shades must share one colour."),
        tf("Two images with the same resolution must always have the same file size.", False,
           "Their colour depths can be different, so one may need more bits for each pixel."),
        tf("A very small picture stretched to fill a screen can look pixelated.", True,
           "Each pixel is drawn larger, so you can see the squares."),
    ],
}

ACTIVITIES = [PIXELS, SETTINGS, QUALITY]
