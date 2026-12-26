"""Builds content/word-igcse/section-6.json (Word for IGCSE ICT, Section 6 Images and Other Objects). Run: python3 scripts/make_word_igcse_section6.py
Word commands used here, for Microsoft 365: Insert > Pictures > This Device, Picture Format > Size (dialog launcher: Layout, Size tab: Lock aspect ratio, Rotation), Rotate (Rotate Right 90, Flip Horizontal),
Wrap Text, Position > More Layout Options, Corrections > Picture Corrections Options, Insert > Shapes, Insert > Text Box > Draw Text Box, Shape Format > Selection Pane, Group, Bring to Front, Insert > Screenshot."""
from make_word_igcse_section1 import FOLDERS, TIP_NAME
from word_igcse_lib import *

T = {
    "This Device": "The choice in the Pictures menu that shows the files on your computer.",
    "Lock aspect ratio": "Keeps the shape of a picture when you type a new size.",
    "Rotate": "Turns a picture around its middle, like a wheel.",
    "Flip": "Makes a mirror picture: left and right, or top and bottom, change places.",
    "Tight": "The text follows the shape of the picture.",
    "In Front of Text": "The object lies on top of the text.",
    "Position": "The settings for the exact place of a picture on the page.",
    "Relative to": "What the place is measured from, such as the margin or the column.",
    "Brightness": "How light or dark a picture is.",
    "Contrast": "How different the light and the dark parts of a picture are.",
    "Text box": "A box with words that you can put anywhere on the page.",
    "Selection Pane": "A list of all the objects on the page.",
    "Group (objects)": "Joins objects, so that they move and change size together.",
    "Layer": "Which object lies on top when they cover each other.",
    "Extract": "Only a part of something, such as a few cells of a spreadsheet.",
    "Screenshot": "A picture of what is on the screen.",
}
REM = {
    1: ["Click where the picture belongs, then insert it.", "Lock aspect ratio stays on, unless the task gives both sizes."],
    2: ["Rotate turns the picture. Flip makes a mirror picture.", "Flip Horizontal changes left and right."],
    3: ["Square puts the text beside the picture. Top and Bottom keeps the sides empty.", "Choose the text wrap before you move the picture."],
    4: ["Use the Position box for an exact place. Do not drag.", "0 cm below Paragraph puts the top of the picture level with the first line."],
    5: ["Brightness makes a picture lighter or darker.", "Contrast makes the difference between light and dark bigger or smaller."],
    6: ["The object at the top of the Selection Pane is in front.", "Group objects that belong together before you move them."],
    7: ["Paste only what the task asks for: the chart or the named cells.", "Every object must fit inside the margins and be easy to read."],
}
term = cards(T)
P1 = "The tower clock is the oldest clock in Larkmere. It has shown the time since 1788, and it has been wrong only twice. The first time, it snowed so hard that the hands could not move."
P2 = "The second time, a pigeon sat on the big hand from ten to four until twenty past. Nobody wanted to disturb her. The people in the square stood still and waited, and the river tram was eighteen minutes late."
P3 = "Every Friday at three, Imani climbs the 142 steps to wind the clock. You can go with her. Wear good shoes, and do not bring an ice cream."
P4 = "The river tram stops right in front of the museum. It leaves every twenty minutes, and it always waits for people who wave. Dogs and clocks travel for free."
INS = {"path": "Insert > Pictures > This Device", "note": "Choose the file and click <strong>Insert</strong>. The picture comes in line with the text, where your cursor is."}
SIZEW = {"path": "Picture Format > Size (small arrow)", "mouse": "Right-click the picture, then click Size and Position", "note": "The two boxes on the tab always keep the proportions. To type both sizes, open the box and clear <strong>Lock aspect ratio</strong>."}
ROT = {"path": "Picture Format > Rotate", "note": "<strong>More Rotation Options</strong> opens the box with <strong>Rotation</strong>, where you can type any angle."}
WRAPW = {"path": "Picture Format > Wrap Text", "note": "You can also click the small <strong>Layout Options</strong> button beside a selected picture."}
POSW = {"path": "Picture Format > Position > More Layout Options", "note": "On the <strong>Position</strong> tab, <strong>Horizontal</strong> has Alignment and <strong>relative to</strong>. <strong>Vertical</strong> has Absolute position and <strong>below</strong>: choose <strong>Paragraph</strong>."}
CORR = {"path": "Picture Format > Corrections > Picture Corrections Options", "note": "The menu shows small samples. For exact numbers, open the options and type them at <strong>Brightness</strong> and <strong>Contrast</strong>."}
SHAPEW = {"path": "Insert > Shapes, and Insert > Text Box > Draw Text Box", "note": "The Selection Pane is on the <strong>Shape Format</strong> and <strong>Picture Format</strong> tabs, with <strong>Group</strong>, <strong>Bring Forward</strong> and <strong>Send Backward</strong>. To group a picture, its text wrap cannot be In Line with Text."}
PASTEW = {"path": "Insert > Screenshot", "win": "Windows + Shift + S", "mac": "Shift + Command + 4", "note": "For Excel: select the chart or the cells, press <kbd>Ctrl</kbd> + <kbd>C</kbd>, then press <kbd>Ctrl</kbd> + <kbd>V</kbd> in Word."}
TIP_RATIO = tip("one size or two", "<em>Resize to a width of 5 cm and maintain the aspect ratio</em>: type one number. <em>Width 5 cm and height 5 cm</em>: clear Lock aspect ratio and type both.")
TIP_FLIP = tip("what does the task show", "Some tasks show a small picture of the result. Look at one part, such as the lamp of the tram, to see if it is turned or flipped.")
TIP_WRAPS = tip("all the parts of an image step", "One image step can have four marks: the size, the text wrap, the horizontal place and the vertical place. Tick each one.")
TIP_ALIGN = tip("align with the text", "<em>Align the top of the image with the top of the text in the paragraph</em> means: Vertical, Absolute position <strong>0 cm</strong>, below <strong>Paragraph</strong>.")
TIP_CORR = tip("can you still see it?", "Images must be fit for purpose. If the brightness is too high, the picture is almost white, and a printed page shows nothing.")
TIP_GROUP = tip("labels on a picture", "A label must be on its object, and it must stay there. Group the label and the arrow, then check the page again.")
TIP_FIT = tip("inside the margins", "A chart or a screenshot that goes into the margin or over other text loses marks. Make it smaller, and keep the numbers readable.")
SZ = ["pic", "picsize", "alt", "select"]
TRAM = lambda **k: picture("tram", **{"w": 9, "h": 6, **k})   # noqa: E731
CELL = lambda **k: picture("cellar", **{"w": 6, "h": 4.5, **k})   # noqa: E731
cap = "This is the cellar of the museum. There are nine steps, a box with old wheels and one clock that nobody can find."
PLAN = picture("plan", 10, 7, "top")
way = "This is the plan of the museum. Buy your ticket first, then go to the long hall."
CELLS = [["Month", "Visitors"], ["March", "420"], ["April", "650"]]
XL = {"chart": "visitors", "cells": CELLS}
rep = ["Report on the Spring", "More people visited the museum this spring than ever before. The chart shows the visitors for each month.", "The first two months were quiet, because the roof was wet and the cat was in a bad mood.", "Most people buy their tickets on our web page now. This is what they see."]
RO6 = ["picsize", "rotate", "select"]
WR6 = ["picsize", "picwrap", "select"]
PO6 = ["picsize", "picwrap", "position", "select"]
CO6 = ["corrections", "picsize", "select"]
SH6 = ["shapes", "pane", "picsize", "picwrap", "position", "select"]
EX6 = ["excel", "shot", "picsize", "picwrap", "position", "select", "crop"]
WATCH = lambda **k: picture("watch", **{"w": 4, "h": 4, **k})   # noqa: E731
TOWER = lambda **k: picture("tower", **{"w": 3, "h": 4, **k})   # noqa: E731


def lessons():
    out = []
    out.append(lesson(
        "insert-and-resize-a-picture", "Insert and Resize a Picture Exactly", "Put a picture in the right place, and give it an exact size.",
        learn("Insert a picture",
              "<p>First decide where the picture goes. Then insert it there.</p><!--term-->"
              "<ol><li>Click at the end of the first paragraph and press <kbd>Enter</kbd>. Now there is an empty line.</li><li>Click <strong>Pictures</strong> and choose <strong>tram.png</strong>.</li><li>Click the picture. New buttons show: <strong>Picture</strong>.</li><li>Click <strong>Alt Text</strong> and describe the picture for people who cannot see it.</li></ol>",
              terms=[term("This Device")], doc=doc(P4, P3, tools=SZ, pics=["tram", "tower"]), after="<p>If the picture is in the wrong place, press <kbd>Delete</kbd> and try again. It is quicker than dragging.</p>", word=INS, cheat=cheat(("Insert > Pictures", "Puts a picture at your cursor"))),
        quiz("You click in the middle of a sentence and insert a picture. Where does it go?", ["In the middle of the sentence", "At the top of the page", "At the end of the document", "In the header"], "A new picture is in line with the text, exactly where your cursor is."),
        learn("An exact size",
              "<p>The picture is 9 cm wide. The task says: width <strong>4.5 cm</strong>, keep the proportions.</p><!--term-->"
              "<ol><li>Click the picture, then click <strong>Size</strong>.</li><li>Type <strong>4.5</strong> at <strong>Width</strong> and press <kbd>Tab</kbd>. The height changes too.</li><li>Click <strong>OK</strong>.</li><li>Open the box again. Clear <strong>Lock aspect ratio</strong> and type a height of <strong>6</strong>. What happens to the tram?</li></ol>",
              terms=[term("Lock aspect ratio")], image=img("exact-size"), doc=doc(with_pics("", TRAM()), P4, tools=SZ, pics=["tram"]), after="<p>Now the tram is stretched. Click <strong>Undo</strong>.</p>", word=SIZEW, cheat=cheat(("Size (small arrow)", "Exact height, width and angle"), ("Lock aspect ratio", "Keeps the shape of the picture")), remember=REM[1]),
        predict("A picture is 8 cm wide and 4 cm high. Lock aspect ratio is on. You type a width of 6 cm. How high is it?", ["3 cm", "4 cm", "2 cm", "6 cm"], "The height is half of the width, before and after."),
        fill("Complete the sentences.", ["To keep the shape, leave Lock", "[[aspect ratio]] on.", "A picture with the wrong shape", "is [[stretched]]."], ["text wrap", "cropped"], "Drag only the corners, or type one size."),
        task("Find the mistake: a thin tram",
             "<p>The task asked for a <strong>width of 6 cm</strong> with the first proportions. Somebody cleared Lock aspect ratio, and now the tram is too thin.</p><p>Make it <strong>6 cm</strong> wide and <strong>not stretched</strong>. The first picture was 9 cm wide and 6 cm high.</p>",
             (d := doc(with_pics("", TRAM(w=3, h=6, alt="A red river tram that drives to the right")), P4, tools=SZ)), "If the width goes from 9 to 6, the height goes from 6 to 4. Clear Lock aspect ratio before you type the two numbers.",
             [PIC("tram", "The picture is 6 cm wide", "Click it and open Size.", width=6), PIC("tram", "The picture has its first proportions", "The height must be 4 cm.", stretched=False)], Sol(d).pic("", TRAM(w=6, h=4, alt="A red river tram that drives to the right"), lines=["Click the picture. Size: clear Lock aspect ratio. Width 6, Height 4."])),
        task("Your turn: two pictures",
             "<ol><li>Insert <strong>tower.png</strong> on the <strong>first</strong> empty line. Make it <strong>5 cm high</strong> and keep the proportions.</li><li>Insert <strong>tram.png</strong> on the <strong>second</strong> empty line. Set the width to <strong>6 cm</strong> and the height to <strong>3 cm</strong>, as the task gives both.</li><li>Write alt text for both pictures.</li></ol>",
             (d := doc("The Tower Clock", "", P1, "How to get there", "", P4, tools=SZ, pics=["tram", "tower", "watch"])), "For the tram, clear Lock aspect ratio.",
             [PIC("tower", "tower.png is 5 cm high and not stretched", "Click it and open Size.", height=5, stretched=False), PIC("tower", "tower.png is on the first empty line", "Click on the empty line above \u201cThe tower clock is\u201d first.", under="The Tower Clock"), PIC("tram", "tram.png is on the second empty line", "Click on the empty line under \u201cHow to get there\u201d first.", under="How to get there"), PIC("tram", "tram.png is 6 cm wide and 3 cm high", "Clear Lock aspect ratio and type both sizes.", width=6, height=3), PIC("tower", "tower.png has alt text", "Click it and click Alt Text.", alt=True), PIC("tram", "tram.png has alt text", "Click it and click Alt Text.", alt=True), ORDER("The text did not change", "Click Undo until the text is back.", "The Tower Clock", "The tower clock is", "How to get there", "The river tram")],
             (lambda s: (s.d.__setitem__("paras", ["The Tower Clock", with_pics("", picture("tower", 3.75, 5, alt="A tall clock tower with a blue roof")), P1, "How to get there", with_pics("", TRAM(w=6, h=3, alt="A red river tram")), P4]), s.say("Click on the first empty line. Pictures: tower.png. Size: Height 5.", "Click on the second empty line. Pictures: tram.png. Size: clear Lock aspect ratio, Width 6, Height 3.", "Click each picture and Alt Text. Describe it."))[-1])(Sol(d)), word=TIP_RATIO),
    ))

    out.append(lesson(
        "rotate-and-flip-a-picture", "Rotate and Flip a Picture", "Turn a picture by an exact angle, or make a mirror picture.",
        learn("Turn it",
              "<p>Rotate turns the picture around its middle.</p><!--term-->"
              "<ol><li>Click the picture.</li><li>Click <strong>Rotate</strong> &gt; <strong>Rotate Right 90\u00b0</strong>. Do it again, until the tram is upright again.</li><li>Open <strong>Size</strong> and type <strong>15</strong> at <strong>Rotation</strong>. Click <strong>OK</strong>.</li></ol>",
              terms=[term("Rotate")], image=img("rotate-and-flip"), doc=doc(with_pics("", TRAM(w=6, h=4)), P4, tools=RO6), after="<p>The angle counts to the right, like the hands of a clock. 345\u00b0 is the same as 15\u00b0 to the left.</p>", word=ROT, cheat=cheat(("Rotate", "Turns a picture"), ("Rotation: 15\u00b0", "An exact angle"))),
        quiz("You click Rotate Right 90\u00b0 four times. What do you see?", ["The picture as it was", "The picture upside down", "A mirror picture", "The picture on its side"], "4 x 90 = 360 degrees, a full turn."),
        learn("Make a mirror picture",
              "<p>The tram drives out of the page. It looks better if it drives towards the text.</p><!--term-->"
              "<ol><li>Click the picture.</li><li>Click <strong>Rotate</strong> &gt; <strong>Flip Horizontal</strong>.</li><li>Look at the words on the tram.</li></ol>",
              terms=[term("Flip")], doc=doc(with_pics("", TRAM(w=6, h=4)), P4, tools=RO6), after="<p>The words are mirrored too. Do not flip a picture with important words in it, unless the task says so.</p>", word=TIP_FLIP, cheat=cheat(("Flip Horizontal", "Left and right change places"), ("Flip Vertical", "Top and bottom change places")), remember=REM[2]),
        predict("A picture shows an arrow that points to the left. You click Flip Horizontal. Where does it point?", ["To the right", "To the left", "Up", "Down"], "Left and right change places."),
        fill("Complete the sentences.", ["To turn a picture by 20 degrees,", "type 20 at [[Rotation]].", "To change left and right, use", "Flip [[Horizontal]]."], ["Vertical", "Height"], "Flip Vertical changes top and bottom."),
        task("Find the mistake: turned, not flipped",
             "<p>The task said: <em>flip the picture so that the tram drives to the <strong>left</strong></em>. Somebody rotated it by 180\u00b0, and now it is upside down.</p>",
             (d := doc(with_pics("", TRAM(w=6, h=4, r=180)), P4, tools=RO6)), "Turn it back first: Rotate Right 90\u00b0 two times, or type 0 at Rotation.", [PIC("tram", "The picture is not turned", "Use Rotate, or type 0 at Rotation.", rotate=0), PIC("tram", "The picture is flipped horizontally", "Use Rotate, Flip Horizontal.", flip="h")],
             Sol(d).pic("", TRAM(w=6, h=4, fh=True), lines=["Click the picture. Size: Rotation 0.", "Rotate: Flip Horizontal."])),
        task("Your turn: size, angle and flip",
             "<ol><li>Make the picture <strong>5 cm</strong> wide and keep the proportions.</li><li>Flip it <strong>horizontally</strong>.</li><li>Turn it by exactly <strong>10\u00b0</strong>.</li></ol>",
             (d := doc(with_pics("", TRAM()), P4, tools=RO6)), "The angle is in the Size box, at Rotation.", [PIC("tram", "The picture is 5 cm wide and not stretched", "Open Size and type the width.", width=5, stretched=False), PIC("tram", "The picture is flipped horizontally", "Use Rotate, Flip Horizontal.", flip="h"), PIC("tram", "The picture is turned by 10\u00b0", "Open Size and type 10 at Rotation.", rotate=10)],
             Sol(d).pic("", TRAM(w=5, h=3.3, fh=True, r=10), lines=["Click the picture. Size: Width 5, Rotation 10.", "Rotate: Flip Horizontal."])),
    ))

    out.append(lesson(
        "wrap-text-around-a-picture", "Wrap Text: Square, Tight, Top and Bottom", "Choose how the text goes around a picture.",
        learn("Text beside the picture",
              "<p>A new picture is in line with the text, like a very big letter. That leaves a lot of empty space.</p><!--term-->"
              "<ol><li>Click the picture and click <strong>Wrap Text</strong> &gt; <strong>Square</strong>.</li><li>Now choose <strong>Tight</strong>. Look at the round edge of the watch.</li><li>Choose <strong>Top and Bottom</strong>. The sides are empty again.</li></ol>",
              terms=[term("Tight")], image=img("wrap-around"), doc=doc(with_pics(P1 + " " + P2, WATCH()), P3, tools=WR6), after="<p>For a square picture, Square and Tight look almost the same. The marker checks the setting, so choose the one in the task.</p>", word=WRAPW, cheat=cheat(("Wrap Text: Square", "Text beside a square around the picture"), ("Wrap Text: Tight", "Text follows the shape"), ("Wrap Text: Top and Bottom", "Text only above and below"))),
        quiz("A task says: text must wrap above and below the image, with none at the sides. Which wrap is it?", ["Top and Bottom", "Square", "Tight", "In Line with Text"], "Square and Tight put text at the sides."),
        learn("On top and behind",
              "<p>Two choices do not move the text at all.</p><!--term-->"
              "<ol><li>Click the picture and choose <strong>In Front of Text</strong>. The picture covers the words.</li><li>Choose <strong>Behind Text</strong>. The words are over the picture.</li><li>Go back to <strong>Square</strong>.</li></ol>",
              terms=[term("In Front of Text")], doc=doc(with_pics(P1 + " " + P2, WATCH()), P3, tools=WR6), after="<p>Behind Text is for a pale picture in the background. If the text is hard to read, it is the wrong choice.</p>", word=TIP_WRAPS, remember=REM[3]),
        predict("A picture is In Line with Text. You type ten words in front of it, in the same line. What does the picture do?", ["It moves along the line, like a letter", "It stays exactly where it is", "It gets smaller", "It covers the words"], "In line means that Word treats it like a letter in the text."),
        fill("Complete the sentences.", ["For text beside the picture,", "choose [[Square]].", "For text only above and below,", "choose [[Top and Bottom]]."], ["Behind Text", "Crop"], "Tight also puts text beside the picture."),
        task("Find the mistake: hidden words",
             "<p>The picture covers the text. Nobody can read the first sentence.</p><p>The task asked for <strong>Square</strong> text wrap and a width of <strong>3.5 cm</strong>.</p>",
             (d := doc(with_pics(P1 + " " + P2, WATCH(k="front")), P3, tools=WR6)), "Click the picture, not the text.", [PIC("watch", "The text wrap is Square", "Click it and use Wrap Text.", wrap="square"), PIC("watch", "The picture is 3.5 cm wide and not stretched", "Open Size.", width=3.5, stretched=False)],
             Sol(d).pic("The tower", WATCH(w=3.5, h=3.5, wrap="left"), lines=["Click the picture. Wrap Text: Square.", "Size: Width 3.5."])),
        task("Your turn: two pictures, two wraps",
             "<ol><li>The watch: <strong>3 cm</strong> wide, <strong>Tight</strong>.</li><li>The tram: <strong>6 cm</strong> wide, <strong>Top and Bottom</strong>.</li></ol><p>Both keep their proportions.</p>",
             (d := doc(with_pics(P1 + " " + P2, WATCH(w=6, h=6)), with_pics(P4, TRAM()), tools=WR6)), "Do one picture at a time.", [PIC("watch", "The watch is 3 cm wide and not stretched", "Open Size.", width=3, stretched=False), PIC("watch", "The text wrap of the watch is Tight", "Use Wrap Text.", wrap="tight"), PIC("tram", "The tram is 6 cm wide and not stretched", "Open Size.", width=6, stretched=False), PIC("tram", "The text wrap of the tram is Top and Bottom", "Use Wrap Text.", wrap="top")],
             Sol(d).pic("The tower", WATCH(w=3, h=3, wrap="left", k="tight"), lines=["Click the watch. Size: Width 3. Wrap Text: Tight."]).pic("The river", TRAM(w=6, h=4, wrap="top"), lines=["Click the tram. Size: Width 6. Wrap Text: Top and Bottom."])),
    ))

    out.append(lesson(
        "line-up-a-picture", "Line Up a Picture Exactly", "Place a picture at the margin, in the column and level with the text.",
        learn("Left or right, by the box",
              "<p>If you drag a picture, it is never exactly at the margin. Use the Position box.</p><!--term--><!--term-->"
              "<ol><li>Click the picture. Its text wrap is Square already.</li><li>Click <strong>Position</strong>.</li><li>Horizontal: <strong>Alignment</strong>, <strong>Right</strong>, relative to <strong>Margin</strong>. Click <strong>OK</strong>.</li></ol>",
              terms=[term("Position"), term("Relative to")], image=img("line-it-up"), doc=doc(with_pics(P1 + " " + P2, TOWER(wrap="left")), P3, tools=PO6), after="<p>On a page with one column, Margin and Column give the same place. On a page with two columns, they do not.</p>", word=POSW, cheat=cheat(("Position > More Layout Options", "The exact place of a picture"), ("Right, relative to Margin", "At the right edge of the text"))),
        quiz("A page has two columns. The picture must be at the right side of its own column. What is it relative to?", ["Column", "Margin", "Page", "Line"], "Margin means the edge of the whole text area."),
        learn("Level with the first line",
              "<p>This picture starts too low. Its top should be level with the first line of the paragraph.</p>"
              "<ol><li>Click the picture and click <strong>Position</strong>.</li><li>Vertical: <strong>Absolute position</strong>. Change <strong>2</strong> to <strong>0</strong> cm below the paragraph. Click <strong>OK</strong>.</li></ol>",
              doc=doc(with_pics(P1 + " " + P2, TOWER(wrap="right", hr="margin", vp=2)), P3, tools=PO6), after="<p>The paragraph with the anchor carries the picture. If the paragraph moves, the picture moves with it.</p>", word=TIP_ALIGN, cheat=cheat(("0 cm below Paragraph", "Level with the first line")), remember=REM[4]),
        predict("The vertical position is 3 cm below Paragraph. You add a new paragraph above it. What happens to the picture?", ["It moves down with its paragraph", "It stays at the same place on the page", "It moves to the next page", "It gets smaller"], "The place is counted from the paragraph, so they move together."),
        fill("Complete the sentences.", ["For the edge of the whole text,", "choose relative to [[Margin]].", "For the top of the paragraph,", "type [[0]] cm."], ["Page", "1"], "Vertical: Absolute position, below Paragraph."),
        task("Find the mistake: in line, so it cannot move",
             "<p>The picture should be on the <strong>right</strong>, relative to the <strong>margin</strong>, with its top level with the first line of its paragraph. It is still <strong>in line</strong> with the text, so the Position box does not work.</p><p>Use <strong>Square</strong> text wrap.</p>",
             (d := doc(with_pics(P1 + " " + P2, TOWER()), P3, tools=PO6)), "Wrap Text first, then Position.", [PIC("tower", "The text wrap is Square", "Use Wrap Text.", wrap="square"), PIC("tower", "The picture is at the right margin", "Position: Right, relative to Margin.", side="right", rel="margin"), PIC("tower", "Its top is level with the first line", "Vertical: 0 cm.", below=0, at_start=True)],
             Sol(d).pic("The tower", TOWER(wrap="right", hr="margin"), lines=["Click the picture. Wrap Text: Square.", "Position: Right, relative to Margin. Vertical 0 cm below the paragraph."])),
        task("Your turn: a full image step",
             "<p>Here is a step as in an exam. Place the picture of the <strong>watch</strong>:</p><ul><li>width <strong>3.2 cm</strong>, keep the aspect ratio</li><li>text wrap <strong>Tight</strong></li><li>aligned <strong>left</strong>, relative to the <strong>column</strong></li><li>top level with the first line of the paragraph that starts with <strong>The second time</strong></li></ul>",
             (d := doc(P1, with_pics(P2, WATCH(w=6, h=6, wrap="right", hr="margin", vp=1.5)), P3, tools=PO6)), "Four settings: Size, Wrap Text and two in Position.", [PIC("watch", "The picture is 3.2 cm wide and not stretched", "Open Size.", width=3.2, stretched=False), PIC("watch", "The text wrap is Tight", "Use Wrap Text.", wrap="tight"), PIC("watch", "The picture is at the left of the column", "Position: Left, relative to Column.", side="left", rel="column"), PIC("watch", "Its top is level with \u201cThe second time\u201d", "Vertical: 0 cm.", below=0, in_="The second time")],
             Sol(d).pic("The second", WATCH(w=3.2, h=3.2, wrap="left", k="tight", hr="column"), lines=["Click the picture. Size: Width 3.2.", "Wrap Text: Tight.", "Position: Left, relative to Column. Vertical 0 cm below the paragraph."])),
    ))

    out.append(lesson(
        "brightness-and-contrast", "Brightness and Contrast", "Make a picture lighter or darker, and clearer.",
        learn("A dark cellar",
              "<p>There is a clock in this picture. Can you see it?</p><!--term-->"
              "<ol><li>Click the picture and click <strong>Corrections</strong>.</li><li>Type <strong>40</strong> at <strong>Brightness</strong> and click <strong>OK</strong>.</li><li>Look again: there are stairs, a box and a clock.</li></ol>",
              terms=[term("Brightness")], image=img("brightness-contrast"), doc=doc(with_pics("", CELL()), cap, tools=CO6), after="<p>Now the picture is light, but it looks foggy. Contrast can help.</p>", word=CORR, cheat=cheat(("Corrections: Brightness", "Lighter (+) or darker (-)"))),
        quiz("A picture is much too light. Which brightness do you try?", ["-20%", "+20%", "0%", "+80%"], "A number below 0 makes it darker."),
        learn("Light parts and dark parts",
              "<p>More contrast makes light parts lighter and dark parts darker.</p><!--term-->"
              "<ol><li>This picture has a brightness of 40%. Click it and click <strong>Corrections</strong>.</li><li>Type <strong>40</strong> at <strong>Contrast</strong> and click <strong>OK</strong>. The stairs are clearer.</li><li>Try <strong>-60</strong>. Everything looks grey.</li></ol>",
              terms=[term("Contrast")], doc=doc(with_pics("", CELL(br=40)), cap, tools=CO6), after="<p>Change the brightness first, then the contrast.</p>", word=TIP_CORR, cheat=cheat(("Corrections: Contrast", "Bigger or smaller difference")), remember=REM[5]),
        predict("You set the brightness to 100%. What does the picture look like?", ["White", "Black", "As it was at the start", "Very colorful"], "At 100%, every part is as light as it can be."),
        fill("Complete the sentences.", ["To make a photo lighter, use", "[[brightness]].", "For a bigger difference between", "light and dark, use [[contrast]]."], ["rotation", "alignment"], "Both are in Picture Corrections."),
        task("Find the mistake: almost white",
             "<p>Somebody typed <strong>90</strong> for the brightness, and the picture is almost gone. The task asked for brightness <strong>+20%</strong> and contrast <strong>+20%</strong>.</p>",
             (d := doc(with_pics("", TRAM(w=6, h=4, br=90)), P4, tools=CO6)), "Open Corrections and type both numbers.", [PIC("tram", "The brightness is +20%", "Open Corrections.", brightness=20), PIC("tram", "The contrast is +20%", "Open Corrections.", contrast=20)], Sol(d).pic("", TRAM(w=6, h=4, br=20, ct=20), lines=["Click the picture. Corrections: Brightness 20, Contrast 20."])),
        task("Your turn: two photos",
             "<ol><li>The cellar: brightness <strong>+40%</strong>, contrast <strong>+20%</strong>.</li><li>The tower: brightness <strong>-20%</strong>, so that it looks like evening. Leave its contrast at 0%.</li><li>Make both pictures <strong>4 cm high</strong> and keep their proportions.</li></ol>",
             (d := doc(with_pics("", CELL()), cap, with_pics("", picture("tower", 6, 8)), P3, tools=CO6)), "Type a minus sign in front of 20 for the tower.", [PIC("cellar", "The cellar has brightness +40% and contrast +20%", "Open Corrections.", brightness=40, contrast=20), PIC("tower", "The tower has brightness -20% and contrast 0%", "Open Corrections.", brightness=-20, contrast=0), PIC("cellar", "The cellar is 4 cm high and not stretched", "Open Size.", height=4, stretched=False), PIC("tower", "The tower is 4 cm high and not stretched", "Open Size.", height=4, stretched=False)],
             (lambda s: (s.d.__setitem__("paras", [with_pics("", CELL(w=5.33, h=4, br=40, ct=20)), cap, with_pics("", picture("tower", 3, 4, br=-20)), P3]), s.say("Click the cellar. Corrections: Brightness 40, Contrast 20. Size: Height 4.", "Click the tower. Corrections: Brightness -20, Contrast 0. Size: Height 4."))[-1])(Sol(d))),
    ))

    ARROW = lambda **k: picture("sarrow", 3.5, 1.6, k="front", **{"z": 1, "hp": 3.5, "vp": 4.2, "fill": "red", **k})   # noqa: E731
    BOX = lambda **k: picture("stext", 4, 1.2, k="front", **{"z": 2, "hp": 0.3, "vp": 5.5, "tx": "Start here", **k})   # noqa: E731
    out.append(lesson(
        "shapes-text-boxes-and-groups", "Shapes, Text Boxes and Groups", "Put a label and an arrow on a picture, and keep them together.",
        learn("A label on a plan",
              "<p>Visitors do not know where to start. Give them a label and an arrow.</p><!--term-->"
              "<ol><li>Click in the sentence under the plan, at the start. Click <strong>Text Box</strong>, type <strong>Start here</strong> and click <strong>OK</strong>.</li><li>Click <strong>Shape Fill</strong> and choose <strong>Yellow</strong>.</li><li>Click <strong>Position</strong>. Absolute position: <strong>11</strong> cm across. Vertical: <strong>0</strong>.</li><li>Click at the start of the sentence again and add a <strong>Right arrow</strong> from <strong>Shapes</strong>.</li></ol>",
              terms=[term("Text box")], image=img("layers-and-groups"), doc=doc(with_pics(way, PLAN), tools=SH6), after="<p>Shapes and text boxes are in front of the text, so you can put them anywhere.</p>", word=SHAPEW, cheat=cheat(("Insert > Shapes", "Arrows, boxes and stars"), ("Insert > Text Box", "Words anywhere on the page"))),
        quiz("Why do you need a text box for a label on a picture?", ["You can put it anywhere, also on the picture", "It has bigger letters", "It is the only way to type in Word", "It makes the picture lighter"], "Normal text stays in its lines."),
        learn("In front, behind and together",
              "<p>The arrow covers a part of the label. The Selection Pane shows the layers.</p><!--term--><!--term--><!--term-->"
              "<ol><li>Click <strong>Selection Pane</strong>. The arrow is at the top of the list, so it is in front.</li><li>Tick <strong>Text Box</strong> and click <strong>Bring to Front</strong>.</li><li>Tick <strong>Text Box</strong> and <strong>Right arrow</strong> and click <strong>Group</strong>.</li></ol>",
              terms=[term("Selection Pane"), term("Layer"), term("Group (objects)")], doc=doc(with_pics(way, PLAN, BOX(vp=4.8, hp=1), ARROW(z=5)), tools=SH6), after="<p>In Word, you can now drag the label and the arrow as one object.</p>", word=TIP_GROUP, cheat=cheat(("Selection Pane", "The list of all objects"), ("Group", "Objects move together"), ("Bring to Front", "On top of all the others")), remember=REM[6]),
        predict("A yellow star is at the bottom of the list in the Selection Pane. A blue box is at the top, and they cover each other. What do you see?", ["The box covers the star", "The star covers the box", "Only the star", "A green star"], "The top of the list is the front."),
        fill("Complete the sentences.", ["To move two objects as one,", "[[group]] them.", "To put an object on top, click", "Bring to [[Front]]."], ["flip", "Back"], "Ungroup makes them single again."),
        task("Find the mistake: the words are hidden",
             "<p>The label <strong>Cafe open</strong> is behind the oval, so nobody can read it. The two objects are also not joined.</p><ol><li>Bring the <strong>text box</strong> to the front.</li><li>Group the <strong>text box</strong> and the <strong>oval</strong>.</li></ol>",
             (d := doc(with_pics(way, PLAN, picture("stext", 4, 1.2, k="front", z=1, hp=10.8, vp=1.9, tx="Cafe open"), picture("soval", 5, 3, k="front", z=4, hp=10.3, vp=1, fill="green")), tools=SH6)), "Open the Selection Pane. Tick only the text box for the first step.", [PIC("stext", "The text box is in front of the oval", "Selection Pane: tick it, Bring to Front.", above="soval"), PIC("stext", "The text box and the oval are one group", "Selection Pane: tick both, Group.", group="soval")],
             Sol(d).pic("This is", PLAN, picture("stext", 4, 1.2, k="front", z=6, g="1", hp=10.8, vp=1.9, tx="Cafe open"), picture("soval", 5, 3, k="front", z=4, g="1", hp=10.3, vp=1, fill="green"), lines=["Selection Pane: tick Text Box. Bring to Front.", "Tick Text Box and Oval. Group."])),
        task("Your turn: a sign for visitors",
             "<ol><li>Click at the start of the sentence. Add a <strong>star</strong> with a <strong>yellow</strong> fill and the words <strong>New</strong> (use <strong>Edit Text</strong>).</li><li>Put it <strong>11 cm</strong> across (absolute position) and <strong>0.5 cm</strong> below the top of the paragraph.</li><li>Add a <strong>text box</strong> with the words <strong>Moon clock</strong>, <strong>11 cm</strong> across and <strong>4 cm</strong> below.</li><li><strong>Group</strong> the star and the text box.</li></ol>",
             (d := doc(with_pics(way, PLAN), tools=SH6)), "Click a shape to see its buttons: Position, Shape Fill and Edit Text.",
             [PIC("sstar", "There is a yellow star with the word New", "Use Shape Fill and Edit Text.", fill="yellow", words="New"), PIC("sstar", "The star is 11 cm across and 0.5 cm below", "Use Position.", left=11, below=0.5), PIC("stext", "There is a text box with Moon clock", "Use Text Box.", words="Moon clock"), PIC("stext", "The text box is 11 cm across and 4 cm below", "Use Position.", left=11, below=4), PIC("sstar", "The star and the text box are one group", "Selection Pane: tick both, Group.", group="stext")],
             Sol(d).pic("This is", PLAN, picture("sstar", 3, 3, k="front", z=1, g="1", hp=11, vp=0.5, fill="yellow", tx="New"), picture("stext", 4, 1.2, k="front", z=2, g="1", hp=11, vp=4, tx="Moon clock"), lines=["Click at the start of the sentence. Shapes: Star. Shape Fill: Yellow. Edit Text: New.", "Position: Absolute position 11 across, 0.5 below.", "Click at the start again. Text Box: Moon clock. Position: 11 across, 4 below.", "Selection Pane: tick Star and Text Box. Group."])),
    ))

    out.append(lesson(
        "charts-extracts-and-screenshots", "Charts, Extracts and Screenshots", "Bring a chart, some cells or a screenshot into your document.",
        learn("From a spreadsheet",
              "<p>You can copy a chart from Excel, or only some of the cells.</p><!--term-->"
              "<ol><li>Click at the end of the paragraph about the chart and press <kbd>Enter</kbd>.</li><li>Click <strong>Paste from Excel</strong> &gt; <strong>The chart</strong>.</li><li>Click the chart. Set its width to <strong>8 cm</strong>.</li></ol>",
              terms=[term("Extract")], image=img("from-other-programs"), doc=doc(*rep, tools=EX6, excel=XL, shots=["tickets"]), after="<p>Do not make a chart too small. The numbers on it must be easy to read.</p>", word=PASTEW, cheat=cheat(("Copy in Excel, paste in Word", "A chart or an extract of the cells"))),
        quiz("A task says: include an extract of the spreadsheet that shows March and April only. What do you copy?", ["The heading row and the rows of March and April", "The whole sheet", "A screenshot of Excel", "Only the numbers"], "An extract is a part. With the headings, the reader knows what the numbers mean."),
        learn("A picture of the screen",
              "<p>For a web page or a program, use a screenshot. It becomes a picture on your page.</p><!--term-->"
              "<ol><li>Click at the end of the last paragraph and press <kbd>Enter</kbd>.</li><li>Click <strong>Screenshot of a window</strong> and choose the ticket page.</li><li>Click it and click <strong>Crop</strong>. Drag the black handle at the top down, until the address bar is gone. Click <strong>Crop</strong> again.</li></ol>",
              terms=[term("Screenshot")], doc=doc(*rep[2:], tools=EX6, excel=XL, shots=["tickets"]), after="<p>Now the reader sees only what matters.</p>", word=TIP_FIT, cheat=cheat(("Insert > Screenshot", "A picture of a window")), remember=REM[7]),
        predict("You paste an extract of cells into Word. Then you change a number in Excel. What happens in Word?", ["Nothing, it is a copy", "The number changes too", "The table goes away", "Word shows an error"], "A normal paste is a copy. Only a linked paste can change later."),
        fill("Complete the sentences.", ["A part of a spreadsheet is an", "[[extract]].", "A picture of the screen is a", "[[screenshot]]."], ["text box", "caption"], "A task may ask for either one, so read carefully."),
        task("Find the mistake: over the edge",
             "<p>The chart is stretched and much too wide, and it covers the text. The task asked for:</p><ul><li>width <strong>9 cm</strong> with the first proportions (10 cm to 6 cm)</li><li>text wrap <strong>Top and Bottom</strong>, <strong>centered</strong></li></ul>",
             (d := doc(rep[0], rep[1], with_pics(rep[2], picture("visitors", 15.5, 4, k="front")), tools=EX6, excel=XL, shots=["tickets"])), "9 cm wide means 5.4 cm high. Clear Lock aspect ratio before you type both.", [PIC("visitors", "The chart is 9 cm wide and not stretched", "Open Size. The height is 5.4 cm.", width=9, stretched=False), PIC("visitors", "The text wrap is Top and Bottom", "Use Wrap Text.", wrap="top"), PIC("visitors", "The chart is centered", "Use Position, Centered.", side="center")],
             Sol(d).pic("The first two", picture("visitors", 9, 5.4, "top", ha="center", hr="column"), lines=["Click the chart. Size: clear Lock aspect ratio. Width 9, Height 5.4.", "Wrap Text: Top and Bottom.", "Position: Centered."])),
        task("Your turn: finish the report",
             "<ol><li>On the <strong>first</strong> empty line, paste the <strong>chart</strong> and make it <strong>7 cm</strong> wide.</li><li>On the <strong>second</strong> empty line, paste the extract, the <strong>cells</strong>.</li><li>On the <strong>last</strong> empty line, add the <strong>screenshot</strong> of the ticket page. Make it <strong>8 cm</strong> wide.</li></ol><p>All pictures keep their proportions.</p>",
             (d := doc(rep[0], rep[1], "", rep[2], "", rep[3], "", tools=EX6, excel=XL, shots=["tickets"])), "Click on the right empty line before each paste.", [PIC("visitors", "The chart is 7 cm wide and not stretched", "Open Size.", width=7, stretched=False), TAB("The extract has the right cells", "Paste from Excel, The cells.", cells=CELLS), PIC("tickets", "The screenshot is 8 cm wide and not stretched", "Open Size.", width=8, stretched=False), PIC("visitors", "There is one chart, on the first empty line", "Click on the empty line under \u201cMore people\u201d first.", count=1, under="More people"), PIC("tickets", "There is one screenshot, on the last empty line", "Click on the last empty line first.", count=1, under="Most people")],
             (lambda s: (s.d.__setitem__("paras", [rep[0], rep[1], with_pics("", picture("visitors", 7, 4.2)), rep[2], *table(CELLS, [8, 8]), rep[3], with_pics("", picture("tickets", 8, 4.8))]), s.say("Click on the first empty line. Paste from Excel: The chart. Size: Width 7.", "Click on the second empty line. Paste from Excel: The cells.", "Click on the last empty line. Screenshot. Size: Width 8."))[-1])(Sol(d))),
    ))

    BT, BB = ("BC-Title", "b f:georgia s:24", "al:center ls:1 sa:12"), ("BC-Text", "f:calibri s:12", "al:justify ls:1.15 sa:8")
    BC = ["Windmill Hill Balloon Club", "Our red and yellow balloon is called Marmalade. She is forty years old, and she still goes up every Sunday when the wind is kind. There is room for three people and one small dog in the basket. The pilot decides how high you go, but the wind decides where. Last summer Marmalade landed in a wedding, and everybody got some cake. Bring a warm hat, because it is cold at 900 m, even in July. Before the flight, everybody helps. It takes twenty minutes and a lot of hot air to fill the balloon. After the flight, everybody helps again, because somebody has to put it all back into the bag.", "Phone the club on Saturday evening. If the birds are quiet, we fly."]

    def club(*pics, m=(2.54,) * 4):
        return [styled(BC[0], BT), with_pics(styled(BC[1], BB), *pics) if pics else styled(BC[1], BB), styled(BC[2], BB)]
    BAL = picture("balloon", 4.5, 6, "right", hr="margin", fh=True, r=5, br=20, ct=20, alt="A red and yellow hot air balloon with a green flag")
    out.append(lesson(
        "section-6-quiz-and-exam-task", "Section 6 Quiz and Exam Task", "Check what you know, then finish the page of a balloon club.",
        learn("What you can do now", "<p>You have finished the first seven lessons. Now you can:</p><ul><li>insert a picture and give it an exact size</li><li>rotate and flip it</li><li>choose the text wrap</li><li>line it up with the margin, the column and the text</li><li>change the brightness and the contrast</li><li>add shapes and text boxes, and group them</li><li>bring in charts, extracts and screenshots</li></ul><p>This lesson has a short quiz and an exam-style task with all the image skills.</p>"),
        quiz("A task gives only a width and says: maintain the aspect ratio. What do you do?", ["Type the width and leave Lock aspect ratio on", "Type the same number for the height", "Clear Lock aspect ratio", "Drag the side handle"], "The height changes by itself."),
        true_false("Flip Horizontal turns a picture upside down.", False, "False. It changes left and right. Flip Vertical changes top and bottom."),
        quiz("Which text wrap follows a round picture most closely?", ["Tight", "Square", "Top and Bottom", "In Line with Text"], "Square keeps a square of empty space around it."),
        quiz("The top of a picture must be level with the first line of its paragraph. What do you type?", ["0 cm below Paragraph", "0 cm below Page", "1 cm below Margin", "0 cm below Line 2"], "Vertical, Absolute position, below Paragraph."),
        true_false("More contrast makes the light and dark parts more different.", True, "True. Less contrast makes a picture look foggy."),
        quiz("Two labels must move together. What do you use?", ["Group", "Sort", "Crop", "Tight"], "You can select them in the Selection Pane first."),
        quiz("What is an extract of a spreadsheet?", ["A part of its cells", "Its file name", "A copy of the whole file", "Its colors"], "Copy only the cells that the task names."),
        fill("Complete the sentences.", ["The list of all objects is the", "[[Selection Pane]].", "How light a picture is, is its", "[[brightness]]."], ["ruler", "contrast"], "Both help when a page has pictures."),
        task("Exam task: Windmill Hill Balloon Club",
             "<p>Finish this page for a balloon club.</p><ol><li>Set all four margins to <strong>2 cm</strong>. <em>(1 mark)</em></li><li>Click at the start of the paragraph that starts with <strong>Our red</strong>. Insert <strong>balloon.png</strong>. <em>(1 mark)</em></li><li>Make it <strong>4.5 cm</strong> wide and keep the aspect ratio. <em>(1 mark)</em></li><li>Text wrap: <strong>Square</strong>. Align the picture <strong>right</strong>, relative to the <strong>margin</strong>, with its top level with the first line of the paragraph. <em>(3 marks)</em></li>"
             "<li>Flip the picture <strong>horizontally</strong>, so that the flag points to the text. Turn it by <strong>5\u00b0</strong>. <em>(2 marks)</em></li><li>Brightness <strong>+20%</strong>, contrast <strong>+20%</strong>. <em>(1 mark)</em></li><li>Add alt text that describes the picture. <em>(1 mark)</em></li><li>In the last sentence, make <strong>Saturday evening</strong> <strong>bold and underlined</strong>. <em>(1 mark)</em></li><li>Save the document as <strong>BALLOON</strong>, a <strong>Word Document</strong>, in the folder <strong>Paper 2</strong>. <em>(1 mark)</em></li></ol>",
             (d := paper(*club(), styles=style_defs(BT, BB), tools=["pic", "picsize", "rotate", "picwrap", "position", "corrections", "alt", "setup", "biu", "select", "save"], pics=["balloon", "tram", "watch"], save={"folders": FOLDERS, "name": "Document1"})),
             "Insert the picture first. While it is selected, use the buttons in the row Picture from left to right.",
             [chk("margins_are", "All margins are 2 cm", "The page {got}.", is_=[2, 2, 2, 2]), PIC("balloon", "The picture is in the right paragraph", "Click at the start of \u201cOur red\u201d, then insert it.", in_="Our red", count=1), PIC("balloon", "The picture is 4.5 cm wide and not stretched", "Open Size.", width=4.5, stretched=False), PIC("balloon", "The text wrap is Square", "Use Wrap Text.", wrap="square"), PIC("balloon", "It is at the right margin, level with the first line", "Use Position.", side="right", rel="margin", below=0, at_start=True), PIC("balloon", "It is flipped horizontally", "Use Rotate.", flip="h"), PIC("balloon", "It is turned by 5\u00b0", "Type 5 at Rotation in the Size box.", rotate=5),
              PIC("balloon", "The brightness and the contrast are +20%", "Open Corrections.", brightness=20, contrast=20), PIC("balloon", "The picture has alt text", "Click Alt Text and describe it.", alt=True), chk("format", "\u201cSaturday evening\u201d is bold and underlined", "\u201cSaturday evening\u201d is {got}.", words="Saturday evening", is_={"bold": True, "underline": True}), SAVED("BALLOON")],
             Sol(d).margins(2, 2, 2, 2).pic("Our red", BAL, lines=["Click at the start of Our red. Pictures: balloon.png.", "Size: Width 4.5, Rotation 5.", "Rotate: Flip Horizontal.", "Wrap Text: Square.", "Position: Right, relative to Margin. Vertical 0 cm below the paragraph.", "Corrections: Brightness 20, Contrast 20.", "Alt Text: A red and yellow hot air balloon with a green flag."]).look("Saturday evening", "b u", "Select Saturday evening. Click Bold and Underline.").save("BALLOON"), project=True, word=TIP_NAME),
        learn("Now try it in Word", "<p>Do the same task in the real program.</p><ol><li>Download the practice file and the picture <strong>balloon.png</strong>. Open the document in Word. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>Do the nine steps of the exam task above.</li><li>Click the picture and check every number in <strong>Size and Position</strong>.</li></ol>", practice=True, after="<p>Compare your document with the model answer. Right-click its picture and look at Size and Position.</p>"),
    ))
    return out


if __name__ == "__main__":
    write_section(6, lessons())
