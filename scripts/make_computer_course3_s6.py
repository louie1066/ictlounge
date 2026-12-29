"""Computer Essentials Advanced, Section 6: Re-encode Video. See computer_course3_lib.py."""
from computer_course3_lib import *

# The pictures of this section: drawn by computer_diagrams3_s6.py.
VIDEOS = "C:\\Users\\Tess\\Videos>"


def video(w=1920, h=1080, fps=30, sec=90, v="hevc", a="aac", vk=16000, ak=192):
    """One video file of the practice window."""
    return {"w": w, "h": h, "fps": fps, "sec": sec, "v": v, "a": a, "vk": vk, **({"ak": ak} if a else {})}


def term_win(files, words, intro=(), commands=(), tips=()):
    """A step's "win" for the practice command window, in Tess's Videos folder."""
    return {"lab": "term", "title": "Command Prompt", "prompt": VIDEOS, "vars": {}, "files": files, "words": words, "intro": list(intro),
            "commands": [{"like": like, "cases": cases} for like, cases in commands], "tips": [{"like": a, "tip": b} for a, b in tips]}


def typed(*lines):
    return [("type", {"line": line}) for line in lines]


def made(label, fail, files, **more):
    """The named files are there, with at least these facts."""
    return check("is", label, fail, what="files", is_=files, **more)


def match(boxes, cards):
    """boxes: (id, label). cards: (id, label, box, why)."""
    return {"lab": "match", "boxes": [{"id": i, "label": t} for i, t in boxes],
            "cards": [{"id": i, "label": t, "box": b, "why": why} for i, t, b, why in cards]}


def puts(cards):
    return [("put", {"card": c[0], "box": c[2]}) for c in cards]


def placed(fail):
    return [check("is", "Every card is in the right box", fail, what="done", is_=True)]


RENAME = ("^(ren|rename|move) .*", [{"bad": True, "out": ["(Stopped by the course)"],
                                     "tip": "Renaming changes the name only. The video inside stays the same. Use ffmpeg."}])

# ---------------------------------------------------------------- 1. Containers and codecs
BOXES = [("box", "Container"), ("pic", "Video codec"), ("snd", "Audio codec")]
CARDS = [("mp4", "MP4", "box", "MP4 is the box that holds the picture and the sound."),
         ("h264", "H.264", "pic", "H.264 is a way of packing the picture."),
         ("aac", "AAC", "snd", "AAC is a way of packing sound."),
         ("mkv", "MKV", "box", "MKV is another kind of box."),
         ("hevc", "HEVC (H.265)", "pic", "HEVC is a way of packing the picture."),
         ("opus", "Opus", "snd", "Opus is a way of packing sound."),
         ("webm", "WebM", "box", "WebM is a container used on web pages.")]

containers = lesson("containers-and-codecs", "Containers and Codecs", "See what is inside a video file and why some videos will not play.",
    learn("A box with things inside", "<p>A video file is like a parcel. The box is called the <strong>container</strong>. Inside it are the "
          "moving picture and, often, the sound.</p><!--term-->"
          "<p>The last part of the file name usually tells you the box: <code>.mp4</code>, <code>.mkv</code>, <code>.mov</code> or "
          "<code>.webm</code>. MOV is Apple's QuickTime format, so you may meet it on videos from an Apple phone.</p>",
          terms=[term("Container", "The kind of file that holds the picture, the sound and other parts together.")],
          image=pic("box-and-contents.svg", "A parcel labelled MP4 with a picture packed by H.264 and sound packed by AAC inside.")),
    learn("How the contents are packed", "<p>A raw video is huge, so the picture and the sound are squeezed. The method used to pack and "
          "unpack them is a <strong>codec</strong>.</p><!--term-->"
          "<p>Picture codecs include H.264, HEVC (also called H.265), VP9 and AV1. Sound codecs include AAC, MP3 and Opus.</p>"
          "<p>Not every box takes every codec. WebM holds only VP8, VP9 or AV1 pictures, with Vorbis or Opus sound.</p>",
          terms=[term("Codec", "The method that packs picture or sound small, and unpacks it to play.")]),
    learn("Why it will not play", "<p>A player needs to understand the codec, not only the box. Two files that both end in <code>.mp4</code> "
          "can have different codecs inside.</p>"
          "<p>Windows may need an extra part from the Microsoft Store before its own apps can play HEVC, AV1 or VP9. For sharing, the safest "
          "choice is usually an <strong>MP4 with H.264 picture and AAC sound</strong>.</p>"),
    task("Your turn: box or contents?", "<p>Tess is sorting words from a list of video files. Click, or tap, a card, then tap the box where it "
         "belongs.</p>", match(BOXES, CARDS), puts(CARDS), placed("Place the cards that are left. A wrong box tells you why."),
         ["Put MP4, MKV and WebM in Container.", "Put H.264 and HEVC in Video codec.", "Put AAC and Opus in Audio codec."],
         "Ask: is this the parcel, or a way of packing what is in it?"),
    learn("A new name is not a new video", "<p>You can change <code>garden.mov</code> to <code>garden.mp4</code> with Rename, but the inside stays "
          "exactly as it was. Some players will cope and others will not.</p>"
          "<p>To change what is inside, or to move it properly into another box, a tool has to write a new file. In this section that tool is "
          "called <strong>FFmpeg</strong>.</p>"),
    fill("Complete the sentences.",
         ["The box that holds picture and sound is the [[container]].", "H.264 is a video [[codec]].", "Renaming a file does not [[convert]] it."],
         ["password", "folder", "delete"],
         "Box, packing method, and a name that changes nothing inside."),
    quiz("Ivan's video ends in .mp4, but one old player shows no picture. What is the likely reason?",
         ["The player does not understand the codec inside", "The file name has too many letters in it",
          "The video was saved in the wrong folder", "The MP4 box can never hold a moving picture"],
         "The ending names the box. The player also has to understand how the picture was packed."),
    learn("What you know now", "<p>You can tell a container from a codec, and you know why two files with the same ending can behave "
          "differently. When you share a video, MP4 with H.264 and AAC is a good place to start. When one will not play, think about what is inside it.</p>",
          remember=["The container is the box.", "A codec packs the picture or the sound.", "Renaming does not convert."]),
)

# ---------------------------------------------------------------- 2. Size and quality
EFFECT = [("small", "Smaller file"), ("big", "Bigger file")]
CHANGES = [("res", "1080p made into 720p", "small", "Fewer dots in each picture usually need less space."),
           ("fps", "60 pictures a second, not 30", "big", "Twice as many pictures usually need more space."),
           ("rate", "A lower bitrate", "small", "Fewer bits each second add up to fewer bytes."),
           ("long", "A longer video", "big", "Every extra second adds more data."),
           ("crfup", "CRF raised from 23 to 28", "small", "A higher CRF number lets more detail go."),
           ("crfdown", "CRF lowered from 23 to 18", "big", "A lower CRF number keeps more detail.")]

size = lesson("size-and-quality", "Size and Quality", "Learn what makes a video big and what you give up to make it small.",
    learn("Three things you can see", "<p><strong>Resolution</strong> is the number of dots across and down, such as 1920 by 1080, called "
          "1080p. <strong>Frame rate</strong> is how many still pictures, or frames, are shown each second.</p><!--term--><!--term-->"
          "<p>More dots and more frames usually mean a bigger file. A smaller resolution that is packed well can look better than a large one "
          "squeezed very hard.</p>",
          terms=[term("Resolution", "How many dots make up the picture, across and down."),
                 term("Frame rate", "How many pictures are shown each second.")]),
    learn("Bitrate decides the size", "<p><strong>Bitrate</strong> is how much data the video uses each second, often written in megabits per "
          "second (Mb/s). Eight bits make one byte.</p><!--term-->"
          "<p>So: <strong>size in MB = Mb/s x seconds / 8</strong>. A 60 second video at 8 Mb/s, picture and sound together, is about "
          "8 x 60 / 8 = <strong>60 MB</strong>. Real files can differ a little.</p>",
          terms=[term("Bitrate", "The amount of data used for each second of video or sound.")],
          image=pic("size-recipe.svg", "A worked sum: 8 megabits a second times 60 seconds, divided by 8, gives 60 megabytes.")),
    learn("Ask for quality instead", "<p>You can also ask for a steady level of quality and let the tool choose the bitrate. This setting is "
          "called <strong>CRF</strong>. A lower number means better quality and a bigger file. A higher number means a smaller file with "
          "less detail.</p><!--term-->"
          "<p>With CRF you cannot know the size in advance. It depends on what is in the video. Try a number, then look at the result.</p>",
          terms=[term("CRF", "A quality setting: a lower number keeps more detail and makes a bigger file.")]),
    task("Your turn: smaller or bigger?", "<p>Imagine that only one thing changes each time. Click, or tap, a card, then tap a box.</p>",
         match(EFFECT, CHANGES), puts(CHANGES), placed("Place the cards that are left. A wrong box tells you why."),
         ["Put 720p, lower bitrate and CRF 28 in Smaller file.", "Put 60 pictures, longer video and CRF 18 in Bigger file."],
         "For CRF, the numbers work the other way round from what you might guess."),
    learn("Keep the original", warn("Keep your original video. Lost detail cannot be put back.")
          + "<p>The usual video codecs are <strong>lossy</strong>: they throw some detail away. Each time you re-encode, which means unpack and "
          "pack again, a little more can go.</p><!--term-->"
          "<p>So always make new copies from the original, not from a copy of a copy.</p>",
          terms=[term("Lossy", "Making a file smaller by throwing some detail away for good.")],
          image=pic("keep-the-original.svg", "An original video making two fresh copies, while a copy of a copy is crossed out.")),
    fill("Complete the rules.",
         ["Size in MB is Mb/s x seconds divided by [[8]].", "A higher CRF number gives a [[smaller]] file.",
          "Make every new copy from the [[original]]."],
         ["100", "bigger", "shortcut"],
         "Eight bits in a byte, a higher CRF for a smaller file, and always the original."),
    quiz("A video runs for 2 minutes at 4 Mb/s. About how big is it?",
         ["About 60 MB", "About 8 MB", "About 480 MB", "About 30 MB"],
         "2 minutes is 120 seconds. 4 x 120 / 8 = 60."),
    learn("What you know now", "<p>You can say what makes a video large, work out a size from its bitrate and choose between a smaller file "
          "and more detail. You also know that lost detail stays lost, so the original is the copy to look after.</p>",
          remember=["Size = bitrate x time / 8.", "Lower CRF means better and bigger.", "Keep the original."]),
)

# ---------------------------------------------------------------- 3. Your first ffmpeg command
INSTALL = "winget install --id Gyan.FFmpeg -e"


def open_day():
    return {"open-day.mov": video()}


first = lesson("your-first-ffmpeg-command", "Your First FFmpeg Command", "Look inside a video, convert it, and change only its container.",
    learn("Get FFmpeg", warn("Install software only with permission. If the PC is not yours, ask an adult first.")
          + "<p><strong>FFmpeg</strong> is a free tool that you use by typing. You met <code>winget</code> in Section 2. This installs a build "
          "of FFmpeg made by Gyan, one of those that the FFmpeg website links to:</p><!--term-->"
          "<p><code>" + INSTALL + "</code></p>"
          "<p>It may ask you to agree to some terms. Then close the window and open a new one. <code>ffmpeg -version</code> checks that it "
          "works.</p>",
          terms=[term("FFmpeg", "A free command tool that reads, converts and writes video and sound.")]),
    learn("Look before you change", "<p>FFmpeg comes with <strong>ffprobe</strong>, which reports what is inside a file and changes nothing. "
          "Type it, a space, then the file name.</p><!--term-->"
          "<p>Look for <strong>Duration</strong> (how long), then the <strong>Video</strong> line (codec, resolution, frames each second) and "
          "the <strong>Audio</strong> line.</p>",
          terms=[term("ffprobe", "The FFmpeg tool that shows the facts about a file.")]),
    learn("Say what goes in and what comes out", "<p>A simple conversion looks like this:</p>"
          "<p><code>ffmpeg -i open-day.mov open-day.mp4</code></p>"
          "<p><code>-i</code> marks the <strong>input</strong>, the file to read. The last name is the <strong>output</strong>, the new file. "
          "Its ending picks the container. FFmpeg usually packs an MP4 with H.264 picture and AAC sound. The original stays as it was.</p>"),
    task("Your turn: look, then convert", "<p>Tess has <code>open-day.mov</code> from the garden's open day. First use <code>ffprobe</code> to "
         "look at it. Then convert it to <code>open-day.mp4</code>. Type each line and press <strong>Enter</strong>. The sizes in this practice "
         "window are estimates.</p>",
         term_win(open_day(), ["ffprobe", "ffmpeg", "-i", "open-day.mov", "open-day.mp4"], commands=[RENAME]),
         typed("ffprobe open-day.mov", "ffmpeg -i open-day.mov open-day.mp4"),
         [check("is", "You have looked inside the original", "Type ffprobe open-day.mov and press Enter.", what="ran", has="ffprobe open-day.mov"),
          made("open-day.mp4 has H.264 picture and AAC sound", "Type ffmpeg -i open-day.mov open-day.mp4, in small letters. If asked to overwrite, type y.",
               {"open-day.mp4": {"v": "h264", "a": "aac"}})],
         ["Type ffprobe open-day.mov and press Enter.", "Type ffmpeg -i open-day.mov open-day.mp4 and press Enter."],
         "ffprobe looks. ffmpeg needs -i before the input, and the new name comes last."),
    learn("Change the box only", "<p>Add <code>-c copy</code> and FFmpeg moves the picture and sound into a new container without packing them "
          "again. This is very fast and loses no quality. The size stays about the same.</p>"
          "<p>It works only if the new container can hold those codecs. It also keeps the old codec, so a player that could not play it still "
          "may not.</p>",
          image=pic("copy-or-encode.svg", "Two routes from a MOV file to an MP4 file: copying the contents, or unpacking and packing them again.")),
    task("Your turn: copy, do not re-encode", "<p>Make <code>open-day-copy.mp4</code> from <code>open-day.mov</code>, using "
         "<code>-c copy</code> after the input. Compare the two sizes in the answer.</p>",
         term_win(open_day(), ["ffmpeg", "-i", "open-day.mov", "-c", "copy", "open-day-copy.mp4"], commands=[RENAME]),
         typed("ffmpeg -i open-day.mov -c copy open-day-copy.mp4"),
         [made("open-day-copy.mp4 holds the same picture and sound", "Put -c copy between the input and the name open-day-copy.mp4. If asked to overwrite, type y.",
               {"open-day-copy.mp4": {"v": "hevc", "a": "aac", "vk": 16000, "ak": 192}})],
         ["Type ffmpeg -i open-day.mov -c copy open-day-copy.mp4", "Press Enter."],
         "Order matters: input first, then -c copy, then the new name."),
    learn("No install? Use the browser", "<p>If you cannot install software on a PC, this site has a "
          "<a href=\"../tools/video-converter.html\">Video Converter</a> with menus for the format, quality and picture size.</p>"
          "<p>Typing commands is still worth learning. You can repeat a command exactly, and you can run it on a whole folder, as you will "
          "soon do.</p>"),
    quiz("What does -c copy do?",
         ["It moves the contents to a new box unchanged", "It makes a second copy of the original file",
          "It packs the picture again at a high quality", "It copies the command ready to use again"],
         "Nothing is encoded again, so it is quick and no quality is lost."),
    learn("What you know now", "<p>You can look inside a video with ffprobe, convert it to an MP4 and change its container without touching "
          "the contents. Your original stays where it was. Next, you will choose the settings yourself to make a video smaller or shorter.</p>",
          remember=["ffprobe looks and changes nothing.", "-i marks the input.", "-c copy changes only the box."]),
)

# ---------------------------------------------------------------- 4. Smaller and shorter
SMALL_VK = round(5200 * (1280 * 720 / 2073600) ** 0.78 * 2 ** ((23 - 28) / 6))   # what the practice window gives for 720p at CRF 28

smaller = lesson("smaller-and-shorter", "Smaller and Shorter", "Shrink a video, cut out a part and remove the sound.",
    learn("Choose your own settings", "<p>You can name the settings between the input and the output.</p>"
          + table(["Option", "Meaning"],
                  ["<code>-c:v libx264</code>", "Pack the picture as H.264"],
                  ["<code>-crf 23</code>", "Quality level (higher is smaller)"],
                  ["<code>-preset slow</code>", "Work longer, usually for a smaller file"],
                  ["<code>-c:a aac</code>", "Pack the sound as AAC"],
                  ["<code>-b:a 128k</code>", "Sound bitrate"])
          + "<p>Options act on the next file named, so their place in the line matters.</p>"),
    learn("Shrink the picture", "<p>To make a 1080p video into 720p, add <code>-vf scale=-2:720</code>. <code>-vf</code> means a change to the "
          "video picture, called a <strong>filter</strong>.</p><!--term-->"
          "<p><code>720</code> is the new height. <code>-2</code> tells FFmpeg to work out the width to match, as an even number. The shape "
          "stays right, so nothing looks stretched.</p>",
          terms=[term("Filter", "A step that changes the picture or sound while FFmpeg works.")]),
    task("Your turn: a small copy to send", "<p>Ivan wants a lighter copy of <code>open-day.mov</code>. Make <code>small.mp4</code>, 720 high "
         "with <code>-crf 28</code>. Type the line below, or tap the pieces in order, then press <strong>Enter</strong>.</p>"
         "<p><code>ffmpeg -i open-day.mov</code><br><code>-vf scale=-2:720 -crf 28 small.mp4</code></p><p>It is all one line.</p>",
         term_win(open_day(), ["ffmpeg", "-i", "open-day.mov", "-vf", "scale=-2:720", "-crf", "28", "small.mp4"]),
         typed("ffmpeg -i open-day.mov -vf scale=-2:720 -crf 28 small.mp4"),
         [made("small.mp4 is 720 high", "Add -vf scale=-2:720 before the name small.mp4. If asked to overwrite, type y.", {"small.mp4": {"w": 1280, "h": 720}}),
          made("small.mp4 uses CRF 28", "Use -crf 28, with no other quality or preset options. Then type y to overwrite.", {"small.mp4": {"vk": SMALL_VK}})],
         ["Type ffmpeg -i open-day.mov -vf scale=-2:720 -crf 28 small.mp4", "Press Enter."],
         "Input first, then the filter, then the quality, then the new name."),
    learn("Cut out a part", "<p><code>-ss</code> gives the <strong>start time</strong> and <code>-to</code> gives the <strong>end time</strong>, "
          "written as hours:minutes:seconds. Put them before <code>-i</code>:</p>"
          "<p><code>ffmpeg -ss 00:00:10 -to 00:00:40</code><br><code>-i open-day.mov clip.mp4</code></p>"
          "<p>It is all one line. This keeps 30 seconds. <code>-to</code> is where the clip ends, not how long it lasts.</p>",
          image=pic("cut-the-clip.svg", "A video timeline with the part from 10 seconds to 40 seconds kept as a clip.")),
    learn("Private parts and sound", warn("Never use <code>-c copy</code> to cut out something private. Hidden footage from outside your times "
                                          "can stay in the file.")
          + "<p>A copied cut can only start cleanly at certain full pictures, called <strong>keyframes</strong>. Leave out <code>-c copy</code> "
          "so FFmpeg re-encodes the clip, then watch it through.</p><!--term-->"
          "<p>To remove the sound, add <code>-an</code>. It is handy when voices should not be shared.</p>",
          terms=[term("Keyframe", "A complete picture that the frames after it are built from.")]),
    task("Your turn: a silent clip", "<p>Someone's private chat can be heard in <code>open-day.mov</code>. Make <code>clip.mp4</code> from "
         "<code>00:00:10</code> to <code>00:00:40</code> with no sound. Re-encode it, then press <strong>Enter</strong>.</p>",
         term_win(open_day(), ["ffmpeg", "-ss 00:00:10", "-to 00:00:40", "-i open-day.mov", "-c copy", "-an", "clip.mp4"]),
         typed("ffmpeg -ss 00:00:10 -to 00:00:40 -i open-day.mov -an clip.mp4"),
         [made("The clip lasts 30 seconds", "Use -ss 00:00:10 and -to 00:00:40, then name clip.mp4. Type y if asked to overwrite.", {"clip.mp4": {"sec": 30}}),
          made("The clip has no sound", "Add -an before the name clip.mp4, then type y to overwrite.", {"clip.mp4": {"a": ""}}),
          made("The picture was packed again", "A copied cut can keep hidden footage. Run the line again without -c copy.", {"clip.mp4": {"v": "h264"}})],
         ["Type ffmpeg -ss 00:00:10 -to 00:00:40 -i open-day.mov -an clip.mp4", "Press Enter."],
         "Times before -i, -an before the new name, and no -c copy."),
    quiz("Which pair of options keeps the video from 5 seconds up to 20 seconds?",
         ["-ss 00:00:05 -to 00:00:20", "-ss 00:00:20 -to 00:00:05", "-ss 00:00:05 -to 00:00:15", "-to 00:00:05 -ss 00:00:20"],
         "-ss is the start and -to is the end time, so the clip lasts 15 seconds."),
    learn("What you know now", "<p>You can choose the quality, shrink the picture, cut out a part and remove the sound. You also know why a "
          "private cut must be re-encoded and checked. Play every new copy right through before you send it to anyone.</p>",
          remember=["scale=-2:720 keeps the shape.", "-to is the end time.", "-an removes sound.", "Re-encode a private cut."]),
)


# ---------------------------------------------------------------- 5. A whole folder
def folder():
    return {"bees.mov": video(sec=40), "compost.mov": video(sec=75), "pond.mov": video(sec=60), "notes.txt": {}}


LOOP = 'for %f in (*.mov) do ffmpeg -i "%f" "small\\%~nf.mp4"'

whole = lesson("a-whole-folder", "A Whole Folder", "Convert every video in a folder with one line or a small batch file.",
    learn("Make a place for the copies", "<p>Ivan has many clips of the garden. Doing them one at a time is slow. First, make a new folder "
          "inside the video folder, so that copies and originals stay apart:</p>"
          "<p><code>mkdir small</code></p>"
          "<p>Do this first. FFmpeg does not make the folder for you, and stops with <em>No such file or directory</em> if it is missing.</p>"),
    learn("One line, every file", "<p>A <strong>for loop</strong> runs a command once for each file that matches:</p><!--term-->"
          "<p><code>for %f in (*.mov) do</code><br><code>ffmpeg -i \"%f\" \"small\\%~nf.mp4\"</code></p>"
          "<p>Type it as one line. <code>*.mov</code> means every name ending in .mov. <code>%f</code> stands for the current file, and "
          "<code>%~nf</code> is its name without the ending. The quotation marks protect names with spaces.</p>",
          terms=[term("For loop", "A command that repeats a job once for each item in a list.")],
          image=pic("loop-folder.svg", "Three MOV files go through FFmpeg one by one into a folder called small as MP4 files.")),
    task("Your turn: convert them all", "<p>This folder has three <code>.mov</code> clips. Make the folder <code>small</code>. Then run the loop "
         "so that each clip gets an MP4 copy inside it. To check, type <code>dir small</code>.</p>",
         term_win(folder(), ["mkdir small", "for %f in (*.mov) do", "ffmpeg -i \"%f\"", "\"small\\%~nf.mp4\"", "dir small"],
                  intro=["(Practice: the folder holds three clips and a note.)"]),
         typed("mkdir small", LOOP),
         [made("The folder small has been made", "Type mkdir small and press Enter.", {"small/": {}}),
          made("All three clips have MP4 copies in small", "Run the whole loop as one line, with one % sign in front of f.",
               {"small/bees.mp4": {"v": "h264"}, "small/compost.mp4": {"v": "h264"}, "small/pond.mp4": {"v": "h264"}})],
         ["Type mkdir small and press Enter.", "Type " + LOOP, "Press Enter."],
         "Folder first, then the loop. At the prompt, one percent sign."),
    learn("The same job in a batch file", warn("A batch file runs every line in it. Read it first, and run only files that you understand.")
          + "<p>Save these lines in Notepad as <code>convert.bat</code>, in the video folder. In a <strong>batch file</strong>, write "
          "<strong>two</strong> percent signs.</p><!--term-->"
          "<p><code>@echo off</code><br><code>cd /d \"%~dp0\"</code><br><code>if not exist small mkdir small</code><br>"
          "<code>for %%f in (*.mov) do ffmpeg -n -i \"%%f\" \"small\\%%~nf.mp4\"</code><br><code>pause</code></p>",
          terms=[term("Batch file", "A text file of commands, ending in .bat, that Windows runs in order.")]),
    learn("Run it safely", "<p><code>cd /d \"%~dp0\"</code> moves to the folder where the batch file is. <code>pause</code> keeps the window "
          "open so you can read it.</p>"
          "<p><code>-n</code> means never overwrite, so finished copies are skipped next time. A half made copy, left after a stopped run, is "
          "skipped too: delete it first.</p>"
          "<p>Files such as <code>a.mov</code> and <code>a.avi</code> would both want the name <code>a.mp4</code>.</p>"),
    fill("Complete the rules.",
         ["At the prompt, write the loop with [[%f]].", "In a batch file, write [[%%f]] instead.", "The option [[-n]] never overwrites a file."],
         ["-y", "$f", "-an"],
         "One percent sign at the prompt, two in a file, and -n to protect what is there."),
    quiz("A batch file with for %%f works, but the same line fails when typed. Why?",
         ["At the prompt the loop needs one percent sign", "At the prompt FFmpeg cannot open MOV files",
          "A loop only works inside an open Notepad", "Typed commands cannot use quotation marks"],
         "Two percent signs are for batch files. Typed lines use one."),
    learn("What you know now", "<p>You can make a folder for new copies, convert every matching file with one line and turn that line into a "
          "batch file. Try a loop on a folder of copies before you trust it with anything that really matters.</p>",
          remember=["Make the output folder first.", "One % at the prompt, two in a batch file.", "-n skips files that exist."]),
)


# ---------------------------------------------------------------- 6. Something went wrong
def seeds():
    return {"seed swap.mov": video(sec=50)}


FIXES = [("again", "New window, then reinstall"), ("name", "Change the line"), ("file", "Check the file")]
PROBLEMS = [("norec", "ffmpeg is not recognized", "again", "Open a new window. If it still fails, install FFmpeg again."),
            ("even", "width not divisible by 2", "name", "Use -2 instead of -1 in the scale filter."),
            ("space", "No such file, and the name has spaces", "name", "Put the whole name in quotation marks."),
            ("webm", "WebM refuses the copied codecs", "name", "Use .mp4 or .mkv, or leave out -c copy."),
            ("sound", "A video plays with no sound", "file", "Run ffprobe and look for an Audio line."),
            ("same", "Cannot edit existing files in-place", "name", "Give the output a new name.")]

trouble = lesson("video-trouble", "Something Went Wrong?", "Read the message, find the cause and fix a video command.",
    learn("Read the last lines", "<p>FFmpeg writes a lot. The reason for a failure is usually near the end.</p>"
          "<p>If Windows says that <code>ffmpeg</code> is <strong>not recognized</strong>, close the window and open a new one. If that does not "
          "help, install it again.</p>"
          "<p><em>No such file or directory</em> often means a typing slip, the wrong folder, or a name with spaces that needs quotation marks: "
          "<code>\"seed swap.mov\"</code>.</p>"),
    learn("It asks to overwrite", warn("Typing <code>y</code> replaces the old file, and there is no undo.")
          + "<p>If the output name is taken, FFmpeg asks <em>Overwrite? [y/N]</em>. The capital N shows the safe answer: press Enter or type "
          "<code>n</code> to keep the old file. Then run the command again with a new name.</p>"
          "<p>The input and output must never be the same file.</p>"),
    learn("Even numbers only", "<p><em>Width not divisible by 2</em> or <em>height not divisible by 2</em> means the new size has an odd number. "
          "It can happen with <code>scale=-1:480</code>.</p>"
          "<p>Use <code>-2</code> instead: <code>scale=-2:480</code>. FFmpeg then picks an even number for the other side.</p>"),
    task("Your turn: fix two problems", "<p>Tess typed <code>ffmpeg -i seed swap.mov -vf scale=-1:480 seed.mp4</code> and it failed. Type a "
         "working line that makes <code>seed.mp4</code> 480 high. Then press <strong>Enter</strong>.</p>",
         term_win(seeds(), ["ffmpeg -i", "\"seed swap.mov\"", "-vf", "scale=-1:480", "scale=-2:480", "seed.mp4"]),
         typed('ffmpeg -i "seed swap.mov" -vf scale=-2:480 seed.mp4'),
         [made("seed.mp4 is made and 480 high", "Put quotation marks round seed swap.mov and use scale=-2:480.", {"seed.mp4": {"h": 480, "w": 854}})],
         ["Type ffmpeg -i \"seed swap.mov\" -vf scale=-2:480 seed.mp4", "Press Enter."],
         "One problem is in the input name, the other in the size."),
    learn("No sound, or will not play", "<p>Run <code>ffprobe</code>. If there is no <strong>Audio</strong> line, the file has no sound, and no "
          "command can bring it back. If there is one, the player may not understand it: re-encode with <code>-c:a aac</code>.</p>"
          "<p>A video that plays in one app but not another is often a codec problem. Make an H.264 and AAC copy in an MP4.</p>"
          "<p>Only convert videos that you made or are allowed to copy.</p>"),
    task("Your turn: choose the next step", "<p>Ivan has six problems. For each one, choose what to do first. Click, or tap, a card, then tap a "
         "box.</p>", match(FIXES, PROBLEMS), puts(PROBLEMS), placed("Place the cards that are left. A wrong box tells you why."),
         ["Put not recognized in New window, then reinstall.", "Put the no sound card in Check the file.", "Put the other four cards in Change the line."],
         "Is it the program, the line you typed or the video itself?"),
    quiz("FFmpeg asks: File 'open-day.mp4' already exists. Overwrite? You want to keep the old one. What do you do?",
         ["Type n, or press Enter", "Type y, then press Enter", "Type yes, to be on the safe side", "Delete the original, then retry"],
         "No is the safe default. Nothing is replaced."),
    learn("What you know now", "<p>You can read an error, answer the overwrite question with care and fix the common faults with names, sizes "
          "and sound. When a command fails, change one thing at a time, so that you can tell which change did the trick.</p>",
          remember=["Read the last lines of the message.", "n keeps the old file.", "Use -2 for even sizes.", "Quote names with spaces."]),
)


# ---------------------------------------------------------------- 7. Quiz and project
def harvest():
    return {"harvest.mov": video(sec=80), "market day.mov": video(sec=45)}


WEB_LOOP = 'for %f in (*.mov) do ffmpeg -i "%f" -vf scale=-2:720 "web\\%~nf.mp4"'
CLIP = "ffmpeg -ss 00:00:05 -to 00:00:25 -i harvest.mov -an web\\clip.mp4"

final = lesson("computer-3-section-6-quiz-and-project", "Section 6 Quiz and Project", "Test what you know, then prepare the harvest videos for sharing.",
    quiz("Which is the usual safest choice for sharing a video?",
         ["MP4 with H.264 picture and AAC sound", "MKV with HEVC picture and Opus sound", "WebM with AV1 picture and Opus sound",
          "MOV with HEVC picture and AAC sound"],
         "More apps and devices can play this mix than the others."),
    quiz("What does ffprobe do to a video?",
         ["Reports what is inside and changes nothing", "Repairs any damaged pictures that it finds",
          "Shrinks the file while keeping the same name", "Plays the video inside the command window"],
         "It only reads the file."),
    quiz("Tess wants a new container with no loss of quality. Which option helps?",
         ["-c copy", "-crf 28", "-an", "-vf scale=-2:720"],
         "-c copy moves the contents without encoding them again, if the new box can hold them."),
    quiz("Why keep the original video after making a small copy?",
         ["Detail lost in the copy cannot be put back", "FFmpeg needs it each time the copy is played",
          "The copy stops working if the original goes", "The original is the only file with a name"],
         "Lossy packing throws detail away for good."),
    quiz("A 40 second video has a total bitrate of 6 Mb/s. About how big is it?",
         ["About 30 MB", "About 240 MB", "About 6 MB", "About 48 MB"],
         "6 x 40 / 8 = 30."),
    task("Project: the harvest videos", "<p>Prepare Tess's harvest videos for the garden's web page.</p>"
         + steps("Look at <code>harvest.mov</code> with ffprobe.",
                 "Make a folder called <code>web</code>.",
                 "Loop over every <code>.mov</code>: make 720 high MP4 copies in <code>web</code>, with the same names.",
                 "From <code>harvest.mov</code>, make <code>web\\clip.mp4</code>, <code>00:00:05</code> to <code>00:00:25</code>, with no sound. "
                 "Re-encode it."),
         term_win(harvest(), ["mkdir web", "for %f in (*.mov) do", "ffmpeg", "-i \"%f\" -vf scale=-2:720", "\"web\\%~nf.mp4\"",
                              "-ss 00:00:05 -to 00:00:25", "-i harvest.mov -an", "web\\clip.mp4"]),
         typed("ffprobe harvest.mov", "mkdir web", WEB_LOOP, CLIP),
         [check("is", "You have looked inside harvest.mov", "Type ffprobe harvest.mov and press Enter.", what="ran", has="ffprobe harvest.mov"),
          made("The folder web has been made", "Make the folder with mkdir web.", {"web/": {}}),
          made("Both videos have 720 high copies in web", "Run the loop with -vf scale=-2:720 and \"web\\%~nf.mp4\" at the end.",
               {"web/harvest.mp4": {"h": 720, "v": "h264"}, "web/market day.mp4": {"h": 720, "v": "h264"}}),
          made("The clip lasts 20 seconds, with no sound", "Use both times and -an, and name it web\\clip.mp4.", {"web/clip.mp4": {"sec": 20, "a": ""}}),
          made("The clip was packed again", "Leave out -c copy and run the clip line again.", {"web/clip.mp4": {"v": "h264"}})],
         ["Type ffprobe harvest.mov", "Type mkdir web", "Type " + WEB_LOOP, "Type " + CLIP],
         "Look, make the folder, loop, then cut. Press Enter after each line.", project=True),
    learn("What you know now", "<p>You can look inside a video, make smaller copies for sharing, cut a clip and repeat a job on a whole folder. "
          "All of this is called <strong>re-encoding</strong> when the picture or sound is packed again.</p><!--term-->"
          "<p>To practise more with commands, try the <a href=\"../cmd-course/index.html\">Command Prompt Basic course</a>.</p>",
          terms=[term("Re-encode", "To unpack picture or sound and pack it again, often with new settings.")],
          remember=["Look first with ffprobe.", "Keep originals and check the copies.", "Share only videos you may copy."]),
)

L = [containers, size, first, smaller, whole, trouble, final]

if __name__ == "__main__":
    write(6, L)
