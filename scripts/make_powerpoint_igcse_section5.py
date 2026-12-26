"""Builds content/powerpoint-igcse/section-5.json (PowerPoint for IGCSE ICT, Section 5 Sound, Video and Movement). Run: python3 scripts/make_powerpoint_igcse_section5.py

Tasks are as in Section 1. Clips, Animation Painter and hidden slides: see part 5 at the top of js/powerpoint-igcse.js. The clips come from scripts/make_powerpoint_igcse_media.py.
All data and tasks are original. Approved cards, Remember sentences, exam task and plan: claude/powerpoint-igcse-section5-proposal.md, with the facts that were checked on 26 Dec 2026.
Not found on a Microsoft page, so in claude/powerpoint-igcse-checks-for-mark.md: a .gif stands still in Normal view, the Start setting of a new audio clip, and Apply To All on a hidden slide."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_powerpoint_igcse_diagrams import ALT  # noqa: E402
from make_powerpoint_igcse_section1 import PC, lines  # noqa: E402
from make_powerpoint_igcse_section2 import same, saved, SAVE_IN  # noqa: E402
from make_powerpoint_igcse_section3 import exact, pic  # noqa: E402
from make_powerpoint_section1 import chk, deck, first, slide  # noqa: E402

BASIC = "../powerpoint-course/"

# Key word cards and Remember boxes, as Mark approved them (26 Dec 2026)
T = {
    "Still image": "A picture that does not move, such as a photo or a drawing.",
    "Animated image": "A picture that moves by itself. It has no sound.",
    ".gif": "The file type of most animated images.",
    "Video clip": "A short film on a slide. It can have sound.",
    ".mp4": "The video file type that works best in PowerPoint.",
    "Playback tab": "The tab with the settings for a video or a sound. Click the clip to see it.",
    "Automatically": "The clip starts by itself when its turn comes on the slide.",
    "When Clicked On": "The clip starts only when you click the clip itself.",
    "In Click Sequence": "The clip starts at your next click anywhere on the slide, or when you press the Spacebar.",
    "Audio clip": "A sound on a slide, such as music or a voice.",
    ".mp3": "A common file type for sound.",
    "Audio icon": "The small speaker on a slide. It shows that there is a sound.",
    "Hide During Show": "Hides the audio icon in the slide show. Use it only if the sound starts automatically.",
    "Play in Background": "The sound starts by itself and goes on when the slides change.",
    "Consistent transitions": "Every slide has the same transition, with the same settings.",
    "Animation effect": "The exam\u2019s name for an animation, such as Appear or Fade.",
    "Animation Painter": "Copies the animation of one object to another object.",
    "With Previous": "The animation plays at the same time as the one before it.",
    "After Previous": "The animation plays by itself when the one before it has finished.",
    "Hidden slide": "A slide that stays in the file but does not show in the slide show.",
    "Hide Slide": "The command that hides a slide. Right-click the slide to find it.",
    "Unhide Slide": "The command that brings a hidden slide back into the show.",
}
REM = {
    1: ["A still image does not move.", "An animated image moves, but has no sound.", "A video clip can have both."],
    2: ["Choose Insert > Video > This Device.", "Then click the video and set Start on the Playback tab."],
    3: ["Choose Insert > Audio > Audio on My PC.", "Put the audio icon where it does not cover any words."],
    4: ["Choose the transition and its Duration first.", "Then click Apply To All."],
    5: ["Use the same effect and the same settings on everything that the task names.", "Do not animate anything else."],
    6: ["Hide a slide, do not delete it.", "The line through its number is your evidence."],
}

# "In PowerPoint" and "Exam tip" boxes
GIF = {"path": "Insert > Pictures > This Device", "note": "An animated image goes in like any other picture. A .gif stands still while you edit and moves in the slide show. PowerPoint for the web cannot play it. On the slides here, it stops after 5 seconds."}
VIDEO = {"path": "Insert > Video > This Device", "note": "Click the video, then open <strong>Playback</strong> and look for <strong>Start</strong>. The same tab has <strong>Play Full Screen</strong> and <strong>Loop until Stopped</strong>. Did you link to the video in place of inserting it? Then keep the video file in the same folder as the presentation."}
AUDIO = {"path": "Insert > Audio > Audio on My PC", "note": "Click the audio icon, then open <strong>Playback</strong>. You find <strong>Start</strong>, <strong>Hide During Show</strong>, <strong>Play in Background</strong> and <strong>Volume</strong> there. Turn the volume down if somebody speaks at the same time."}
TRANS = {"path": "Transitions > Fade, then Duration, then Apply To All", "note": "<strong>Apply To All</strong> copies what is set at that moment. If you change one slide after that, only that slide changes. Click <strong>Apply To All</strong> again to make them all the same."}
PAINT = {"path": "Animations > Animation Painter", "note": "Click the object that has the animation, click <strong>Animation Painter</strong>, then click the other object. The <strong>Start</strong> list has more than On Click: <strong>With Previous</strong> plays an animation at the same time as the one before it, and <strong>After Previous</strong> plays it right after. Use them only if the task asks."}
HIDE = {"mouse": "right-click the slide in the list on the left, then click <strong>Hide Slide</strong>.", "note": "The command is also in <strong>Slide Show</strong> &gt; <strong>Hide Slide</strong>. A line shows through the number of the slide. On a Mac, there is another sign on it. To bring the slide back, right-click it and choose <strong>Unhide Slide</strong>."}
TIP_TYPE = {"exam": True, "title": "Exam tip: read the file name", "note": "The task gives you the file name. Look at its ending too: <strong>wheel.png</strong> and <strong>wheel.gif</strong> can show the same drawing, but only one of them moves."}
TIP_START = {"exam": True, "title": "Exam tip: how does it start?", "note": "Look for the words <strong>automatically</strong> or <strong>when clicked</strong> in the task. Set <strong>Start</strong>, then run the slide show to check it."}
TIP_ICON = {"exam": True, "title": "Exam tip: the icon is an object too", "note": "The audio icon must not cover any words or pictures. If the task names a place, such as the bottom right corner, put it there."}
TIP_SAME = {"exam": True, "title": "Exam tip: consistent", "note": "<strong>Consistent</strong> means the same on every slide: the same effect and the same time. Do <strong>Apply To All</strong> as your last step for transitions."}
TIP_ONLYTHIS = {"exam": True, "title": "Exam tip: only what the task names", "note": "If the task says <strong>animate the bullets</strong>, leave the titles and the pictures alone. Then check that each bullet comes on its own click."}
TIP_HIDE = {"exam": True, "title": "Exam tip: your evidence", "note": "Take the screenshot of the slide list on the left, so that the line through the slide number is easy to see. When you print, leave the hidden slide out if the task says so."}
TIP_LAST = {"exam": True, "title": "Exam tip: count the slides", "note": "A slide that you hide is still slide 5. If your last slide is number 5 and not 6, you deleted a slide."}


def term(word):
    return {"word": word, "say": T[word]}


def img(name):
    return {"src": f"powerpoint-igcse/{name}.svg", "alt": ALT[name], "width": 640, "height": 480}


def beside(title, *points, pics=(), **kw):   # Two Content with the bullets on the left
    return {"layout": "two", "title": title, "body": list(points), **({"pics": list(pics)} if pics else {}), **kw}


def media(label, n, clip, what="The clip", **kw):
    return {**chk("media", label, what + " {got}.", slide=n, of={"pic": clip}), **kw}


def tidy(n, what="Nothing"):
    return chk("tidy", f"Slide {n}: nothing covers any words", "{got}.", slide=n)


def hidden(label, *ns):
    return chk("hidden", label, "{got}.", slides=list(ns))


def moving(label, *of, is_="appear"):
    return chk("moving", label, "{got}.", of=[list(x) for x in of], is_=is_, by=True)


def trans(label, kind, seconds):
    return chk("transition", label, "{got}.", is_=[kind], min=seconds, max=seconds)


def box2(name, start="", w=14.39, ratio=9 / 16, **kw):   # a clip that fills the right box of Two Content, as js/powerpoint-course.js puts it there
    h = w * ratio
    x = 17.14 + (14.39 - w) / 2
    p = pic(name, round(x, 2), round(5.07 + (12.09 - h) / 2, 2), round(w, 2), round(h, 2), box="body2", **kw)
    return {**p, **({"st": start} if start else {})}


def mov(tr, du, **kw):
    return {"mov": {"tr": tr, "du": du, **kw}}


SHOWS = ["show", "pic", "video", "audio", "playback", "exact"]
MOVE = ["show", "transitions"]
ANIM = ["show", "animations", "anpaint"]

# Decks (all made up)
COCOA = first("The Hot Chocolate Stall", "Warm drinks in the park")
CUP = ("Made with real milk", "Ready in two minutes")
FAIR = first("School Science Fair", "Twelve projects in one hall")
WIND = first("Our Wind Farm Visit", "What Year 9 saw on the hill")
BLADES = ("Three blades on each tower", "The wind turns the blades")
PUPPET = first("The Little Puppet Theatre", "Shows for everyone")
STAGE = ("Two puppets on a small stage", "The show takes 20 minutes")
TRAIN = first("Junction Road Train Museum", "Old trains, big wheels")
STEAM = ("It needs coal and water", "It pulled ten coaches")
DANCE = first("Two Left Feet Dance Studio", "Learn a dance in one hour")
STEPS = ("Listen to the beat first", "Clap with the drum", "Then move your feet")

# The exam task, as Mark approved it
MARBLE = [first("Clatter Lane Marble Run Museum", "Where marbles race"), beside("What is a marble run?", "A track for a small glass ball", "The marble rolls down by itself", "Bends and jumps make it fun"),
          slide("Hear the finish bell", "The bell rings when a marble wins", "Listen for it in every room"), slide("Things to do", "Race a marble", "Build your own track", "Visit the shop"), slide("Staff rota", "Monday: Ines", "Tuesday: Omar", "Wednesday: Priya"),
          beside("Plan your visit", "Open from 10 until 5", "Closed on Thursday", "Free for under-fives")]
MARBLE_STEPS = ["[Insert marble-run.mp4 on slide 2]", "[Clip marble-run.mp4, slide 2: Start Automatically]", "[Insert finish-bell.mp3 on slide 3]", "[Picture finish-bell.mp3, slide 3: 30.5 cm from the left, 15.8 cm from the top]", "[Clip finish-bell.mp3, slide 3: Start When Clicked On]",
                "[Insert spinning-wheel.gif on slide 6]", "[Picture spinning-wheel.gif, slide 6: 5 cm high]", "[Alt text spinning-wheel.gif, slide 6: A wheel with marbles spinning]", "[Transition of all slides: Fade, 1 second]", "[Animate text, slide 4: Appear, By Paragraph]", "[Animate text, slide 6: Appear, By Paragraph]", "[Hide slide 5]"]


def lessons():
    out = []

    # ---------- Lesson 1 ----------
    out.append({
        "id": "still-animated-or-video", "title": "Still Images, Animated Images and Video",
        "summary": "Tell the three apart, and insert an animated image that moves in the slide show.",
        "steps": [
            {"type": "learn", "title": "Three kinds of picture",
             "html": "<p>A slide can show more than a photo. The exam uses three names, and each one needs a different file.</p><!--term--><!--term--><!--term--><!--term-->",
             "terms": [term("Still image"), term("Animated image"), term(".gif"), term("Video clip")], "image": img("still-animated-video"), "powerpoint": GIF,
             "after": f"<p>Use media that you made yourself, or check the licence first. <a href=\"{BASIC}pictures-you-are-allowed-to-use.html\">Pictures You Are Allowed to Use</a> in PowerPoint Basic shows you how.</p>",
             "cheat": [{"code": ".png, .jpg", "say": "A still image"}, {"code": ".gif", "say": "Most animated images"}, {"code": ".mp4", "say": "A video clip"}]},
            {"type": "quiz", "ask": "Which file moves on the slide but never has any sound?",
             "options": ["steam.gif", "steam.png", "steam.mp4", "steam.jpg"],
             "answer": 0, "explain": "A .gif can be an animated image. It moves, but it has no sound."},
            {"type": "learn", "title": "See it move",
             "html": "<p>While you edit, an animated image looks like a normal picture. You see it move in the slide show.</p><p>Try it:</p><ol><li>Click <strong>Pictures</strong>, then <strong>hot-chocolate.gif</strong>. It goes into the empty box.</li><li>Click <strong>From Current Slide</strong>. Watch the steam.</li><li>Click <strong>End show</strong>.</li></ol>",
             "deck": deck(beside("What makes it so good?", *CUP), tools=SHOWS[:2] + ["alt", "size"], pics=["hotchocolate", "chocolatestill"], at=1),
             "after": "<p>Does your device ask for less movement? Then click the round Play button on the picture.</p>",
             "cheat": [{"code": "Insert > Pictures", "say": "Add a still image or an animated image"}], "remember": REM[1]},
            {"type": "quiz", "title": "Predict the result", "ask": "Zara inserted this .gif. She looks at the slide in Normal view and nothing moves. What should she do?",
             "deck": deck(beside("What makes it so good?", *CUP, pics=[box2("hotchocolate", w=10.08, ratio=1.2, alt="A steaming cup of hot chocolate")])),
             "options": ["Start the slide show", "Insert it a second time", "Add a transition", "Change it to a .png"],
             "answer": 0, "explain": "A .gif stands still while you edit. The slide show plays it."},
            {"type": "fill", "ask": "Complete the sentences about the three kinds.",
             "code": ["A [[still]] image never moves.", "An [[animated]] image moves,", "but it has no [[sound]].", "A [[video]] clip can have both."],
             "extra": ["colour", "slide"], "explain": "Read the task, find the word, then look at the ending of the file name."},
            {"type": "code", "title": "Find the mistake: it does not move",
             "html": "<p>The task was: insert the <strong>animated image</strong> of the cup to the right of the bullets.</p><p>Someone inserted a <strong>.png</strong>. Delete it and insert the right file.</p>",
             "deck": deck(COCOA, beside("What makes it so good?", *CUP, pics=[box2("chocolatestill", w=10.08, ratio=1.2, alt="A cup of hot chocolate")]), tools=SHOWS[:2] + ["alt", "size"], pics=["hotchocolate", "chocolatestill"], at=2), "powerpoint": TIP_TYPE,
             "hint": "Click the picture and press Delete. Then click Pictures and look for the file that ends in .gif.",
             "checks": [chk("picture", "The still image is gone", "The picture hot-chocolate.png {got}.", slide=2, pic="chocolatestill", gone=True), media("The animated image is on the right", 2, "hotchocolate", "The animated image", side="right"), same(COCOA, beside("What makes it so good?", *CUP))],
             "solution": lines([COCOA, beside("What makes it so good?", *CUP)], "[Delete hot-chocolate.png from slide 2]", "[Insert hot-chocolate.gif on slide 2]")},
            {"type": "code", "title": "Your turn: a wheel for the science fair",
             "html": "<p>One project at the fair is a spinning wheel.</p><ol><li>Slide 2: insert the <strong>animated image</strong> spinning-wheel.gif to the <strong>right of the bullets</strong>.</li><li>Give it this alt text: <strong>A wheel with coloured balls turning</strong></li><li>Run the slide show <strong>from the beginning to the end</strong> and see it move.</li></ol>",
             "deck": deck(FAIR, beside("The balance wheel", "Built by Year 8", "It turns for ten minutes"), slide("Come and vote", "Choose your favourite project"), tools=SHOWS[:2] + ["alt", "size"], pics=["wheelstill", "spinningwheel"], at=2),
             "hint": "Two files look the same. Choose the one that ends in .gif. Click the picture on the slide, then Alt Text. For the show, click From Beginning and go on to the end.",
             "checks": [media("The animated image is on the right", 2, "spinningwheel", "The animated image", side="right"), {**chk("alttext", "Its alt text is as in the task", "The picture {got}.", slide=2, of={"pic": "spinningwheel"}), "is": "A wheel with coloured balls turning"},
                        chk("show", "You ran the whole slide show", "Run the show from the beginning to the last slide. It {got}.")],
             "solution": lines([FAIR, beside("The balance wheel", "Built by Year 8", "It turns for ten minutes"), slide("Come and vote", "Choose your favourite project")], "[Insert spinning-wheel.gif on slide 2]", "[Alt text spinning-wheel.gif, slide 2: A wheel with coloured balls turning]", "[Run the slide show from slide 1]")},
        ]})

    # ---------- Lesson 2 ----------
    turbine = lambda **kw: beside("How it works", *BLADES, pics=[box2("windturbine", alt="Wind turbines turning on a green hill", **kw)])   # noqa: E731
    out.append({
        "id": "insert-a-video-clip", "title": "Insert a Video Clip",
        "summary": "Insert a video, give it the right size, and choose how it starts.",
        "steps": [
            {"type": "learn", "title": "A video on a slide",
             "html": "<p>A video clip goes on a slide like a picture. You can move it and resize it. It also has settings of its own.</p><!--term--><!--term-->",
             "terms": [term(".mp4"), term("Playback tab")], "powerpoint": VIDEO,
             "after": "<p>On the slides here, the settings are buttons that show when you click the video. The video has no sound.</p>",
             "cheat": [{"code": "Insert > Video > This Device", "say": "Add a video from your computer"}]},
            {"type": "learn", "title": "Three ways to start",
             "html": "<p>The <strong>Start</strong> list on the Playback tab has three choices.</p><!--term--><!--term--><!--term-->",
             "terms": [term("Automatically"), term("When Clicked On"), term("In Click Sequence")], "image": img("how-a-video-starts"),
             "after": "<p>A new video has <strong>In Click Sequence</strong>. So if you do nothing, it waits for a click.</p>",
             "cheat": [{"code": "Playback > Start", "say": "Automatically, When Clicked On or In Click Sequence"}]},
            {"type": "quiz", "ask": "A video must play as soon as the slide comes, with no click at all. Which Start setting is it?",
             "options": ["Automatically", "When Clicked On", "In Click Sequence", "Play Full Screen"],
             "answer": 0, "explain": "Automatically means that the video starts by itself when its turn comes."},
            {"type": "learn", "title": "Try all three",
             "html": "<p>Try it:</p><ol><li>Click <strong>Video</strong>, then <strong>puppet-show.mp4</strong>.</li><li>Click <strong>From Current Slide</strong>. The video waits. Click anywhere: now it plays.</li><li>End the show. Click the video, then <strong>Start</strong> &gt; <strong>Automatically</strong>.</li><li>Run the show again. Nobody has to click.</li><li>Try <strong>When Clicked On</strong> too.</li></ol>",
             "deck": deck(beside("Come to the show", *STAGE), tools=SHOWS, media=["puppetshow"], at=1),
             "after": "<p>With <strong>When Clicked On</strong>, a click beside the video brings the next slide. You must click the video itself.</p>", "remember": REM[2]},
            {"type": "quiz", "title": "Predict the result", "ask": "This video has the setting When Clicked On. In the show, Leo clicks the title. What happens?",
             "deck": deck(turbine(start="click")),
             "options": ["The next slide comes", "The video starts", "The video starts again", "The title moves"],
             "answer": 0, "explain": "The video waits for a click on the video itself. A click anywhere else goes on to the next slide."},
            {"type": "fill", "ask": "Complete the steps for a video.",
             "code": ["[[Insert]] > Video > This Device.", "Click the video.", "Open the [[Playback]] tab.", "Set [[Start]].", "Run the [[slide show]] to test it."],
             "extra": ["Design", "Duration"], "explain": "The test at the end shows you if the video really starts as the task says."},
            {"type": "code", "title": "Find the mistake: it waits for a click",
             "html": "<p>The task was: the video must <strong>start automatically</strong>.</p><p>Now it waits for a click. Change the Start setting. Do not move the video.</p>",
             "deck": deck(WIND, turbine(), tools=SHOWS, media=["windturbine"], at=2), "powerpoint": TIP_START,
             "hint": "Click the video. Then click Start and choose Automatically.",
             "checks": [media("The video starts automatically", 2, "windturbine", "The video", start="auto"), exact("The video still has its size and place", 2, {"pic": "windturbine"}, w=14.39, x=17.14)],
             "solution": lines([WIND, beside("How it works", *BLADES)], "[Clip wind-turbine.mp4, slide 2: Start Automatically]")},
            {"type": "code", "title": "Your turn: the blades turn",
             "html": "<p>Finish the slide about the visit.</p><ol><li>Slide 2: insert the video clip <strong>wind-turbine.mp4</strong>.</li><li>Make it <strong>12 cm wide</strong>. The height must follow.</li><li>Put it to the <strong>right of the bullets</strong>. It must not cover any words.</li><li>It must start only <strong>when it is clicked on</strong>.</li><li>Save the file as <strong>wind-farm</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(WIND, beside("How it works", *BLADES), slide("What we learned", "One tower gives power to many homes"), tools=SHOWS, media=["windturbine", "puppetshow"], save=SAVE_IN, at=2),
             "hint": "Click Video and choose the file. Click Size & Position and type 12 for the width. Lock aspect ratio is on, so the height follows. Then click Start.",
             "checks": [media("The video is on the right", 2, "windturbine", "The video", side="right"), exact("It is 12 cm wide and not stretched", 2, {"pic": "windturbine"}, w=12, h=6.75), media("It starts when it is clicked on", 2, "windturbine", "The video", start="click"), tidy(2), saved("wind-farm")],
             "solution": lines([WIND, beside("How it works", *BLADES), slide("What we learned", "One tower gives power to many homes")], "[Insert wind-turbine.mp4 on slide 2]", "[Picture wind-turbine.mp4, slide 2: 12 cm wide]", "[Clip wind-turbine.mp4, slide 2: Start When Clicked On]", "[Save as wind-farm in Paper 2]")},
        ]})

    # ---------- Lesson 3 ----------
    whistle = lambda **kw: slide("The old steam train", *STEAM, pics=[pic("trainwhistle", 30.5, 15.8, 2.2, 2.2, alt="The sound of a train whistle", **kw)])   # noqa: E731
    out.append({
        "id": "insert-an-audio-clip", "title": "Insert an Audio Clip",
        "summary": "Add a sound, put its icon in a good place, and choose how it starts.",
        "steps": [
            {"type": "learn", "title": "A sound with a small icon",
             "html": "<p>A sound has nothing to look at, so PowerPoint shows a small speaker for it.</p><!--term--><!--term--><!--term-->",
             "terms": [term("Audio clip"), term(".mp3"), term("Audio icon")], "image": img("place-for-the-audio-icon"), "powerpoint": AUDIO,
             "cheat": [{"code": "Insert > Audio > Audio on My PC", "say": "Add a sound from your computer"}]},
            {"type": "quiz", "ask": "Where does the audio icon go on a slide with a title and four bullets?",
             "options": ["In an empty corner", "On the first bullet", "In the middle of the slide", "On the title"],
             "answer": 0, "explain": "The icon is an object like a picture. It must not cover any words."},
            {"type": "learn", "title": "Hide the icon, or keep it?",
             "html": "<p>The Start setting works as for a video. A sound has two settings more.</p><!--term--><!--term--><p>Try it:</p><ol><li>Click <strong>Audio</strong>, then <strong>train-whistle.mp3</strong>. The icon comes in the middle.</li><li>Drag it to the bottom right corner.</li><li>Click <strong>Start</strong> &gt; <strong>Automatically</strong>.</li><li>Run the show. Click <strong>Sound on</strong> to hear it.</li><li>End the show, click <strong>Hide During Show</strong> and run it again.</li></ol>",
             "terms": [term("Hide During Show"), term("Play in Background")], "deck": deck(slide("The old steam train", *STEAM), tools=SHOWS, media=["trainwhistle"], at=1),
             "after": "<p>The show here is quiet until you click <strong>Sound on</strong>, so your class can work in peace. Play in Background is only in the real program.</p>",
             "cheat": [{"code": "Playback > Hide During Show", "say": "Only for a sound that starts automatically"}], "remember": REM[3]},
            {"type": "quiz", "title": "Predict the result", "ask": "The icon is hidden during the show, and the sound starts When Clicked On. What happens in the show?",
             "deck": deck(whistle(st="click", hs=True)),
             "options": ["Nobody can start the sound", "The sound starts by itself", "The sound starts at any click", "The sound plays twice"],
             "answer": 0, "explain": "To start it, you must click the icon. But the icon is not there."},
            {"type": "fill", "ask": "Complete the sentences about sound.",
             "code": ["The speaker is the audio", "[[icon]].", "It must not cover any [[words]].", "Hide it only if the sound", "starts [[automatically]]."],
             "extra": ["slides", "loudly"], "explain": "These are the two things to check after you add a sound."},
            {"type": "code", "title": "Find the mistake: a sound nobody can start",
             "html": "<p>The task was: the sound must start only <strong>when its icon is clicked on</strong>.</p><p>The Start setting is right, but the icon is not there in the show. Put it right.</p>",
             "deck": deck(TRAIN, whistle(st="click", hs=True), tools=SHOWS, media=["trainwhistle"], at=2), "powerpoint": TIP_ICON,
             "hint": "Click the speaker on the slide. The button Hide During Show is on. Click it to turn it off. Leave the Start setting as it is.",
             "checks": [media("The icon shows in the slide show", 2, "trainwhistle", "The sound", hide=False), media("The sound starts when it is clicked on", 2, "trainwhistle", "The sound", start="click")],
             "solution": lines([TRAIN, slide("The old steam train", *STEAM)], "[Clip train-whistle.mp3, slide 2: Show the icon]")},
            {"type": "code", "title": "Your turn: a beat for the dancers",
             "html": "<p>Slide 2 needs a drum.</p><ol><li>Insert the audio clip <strong>drum-beat.mp3</strong> on slide 2.</li><li>Put its icon in the <strong>bottom right corner</strong>. It must not cover any words.</li><li>The sound must start <strong>automatically</strong>.</li><li><strong>Hide</strong> the icon during the show.</li><li>Save the file as <strong>dance-studio</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(DANCE, slide("Find the beat", *STEPS), slide("Join a class", "Beginners: Monday at 5"), tools=SHOWS, media=["drumbeat", "finishbell"], save=SAVE_IN, at=2),
             "hint": "The icon comes in the middle of the slide. Drag it to the corner, or click Size & Position and type 30.5 and 15.8. Then use Start and Hide During Show.",
             "checks": [media("The sound is in the bottom right corner", 2, "drumbeat", "The sound", corner="br"), tidy(2), media("It starts automatically", 2, "drumbeat", "The sound", start="auto"), media("Its icon is hidden during the show", 2, "drumbeat", "The sound", hide=True), saved("dance-studio")],
             "solution": lines([DANCE, slide("Find the beat", *STEPS), slide("Join a class", "Beginners: Monday at 5")], "[Insert drum-beat.mp3 on slide 2]", "[Picture drum-beat.mp3, slide 2: 30.5 cm from the left, 15.8 cm from the top]", "[Clip drum-beat.mp3, slide 2: Start Automatically, Hide During Show]", "[Save as dance-studio in Paper 2]")},
        ]})

    # ---------- Lesson 4 ----------
    pup = lambda *m: [{**s, **(mov(*k) if k else {})} for s, k in zip([PUPPET, slide("This month", "The lost sock", "A dragon at the door"), slide("Tickets", "Small seats at the front", "Family ticket for four"), slide("Find us", "Behind the library")], m)]   # noqa: E731
    P0, F07 = pup(None, None, None, None), ("fade", 0.7)
    talk = [TRAIN, slide("The old steam train", *STEAM), slide("The first electric train", "Quiet and fast", "It needs no coal"), slide("Drive one yourself", "Try the driver\u2019s seat"), slide("Plan your visit", "Open every weekend")]
    out.append({
        "id": "the-same-transition-on-every-slide", "title": "The Same Transition on Every Slide",
        "summary": "Set the effect and its Duration once, then give them to every slide.",
        "steps": [
            {"type": "learn", "title": "One look for the whole talk",
             "html": "<p>You know transitions from PowerPoint Basic. In the exam, the important word is <strong>consistent</strong>.</p><!--term--><p>You do not set the slides one by one. You set one slide, and then you give its transition to all the others.</p>",
             "terms": [term("Consistent transitions")], "image": img("set-once-apply-to-all"), "powerpoint": TRANS,
             "after": f"<p>New to transitions? Do <a href=\"{BASIC}add-a-transition.html\">Add a Transition</a> first.</p>",
             "cheat": [{"code": "Transitions > Apply To All", "say": "Every slide gets the transition and the Duration of this slide"}]},
            {"type": "quiz", "ask": "You choose Fade, click Apply To All, and then change the Duration of slide 1 to 2 seconds. What is true now?",
             "options": ["Only slide 1 has the new Duration", "All the slides have the new Duration", "All the slides lose the transition", "Slide 1 loses the transition"],
             "answer": 0, "explain": "Apply To All copies what is set at that moment. What you change later stays on that one slide."},
            {"type": "learn", "title": "Set it, then share it",
             "html": "<p>Try it:</p><ol><li>Click <strong>Transition</strong>, then <strong>Fade</strong>.</li><li>Type <strong>1.5</strong> for the Duration and press <kbd>Enter</kbd>.</li><li>Look at the small pictures. Only one slide has a star.</li><li>Click <strong>Apply To All</strong>. Now every slide has a star.</li></ol>",
             "deck": deck(*P0, tools=MOVE, at=1), "after": "<p>The star says that something moves on this slide. PowerPoint shows it too.</p>",
             "cheat": [{"code": "Transitions > Duration", "say": "How long the transition takes, in seconds"}], "remember": REM[4]},
            {"type": "quiz", "title": "Which mark is lost?", "ask": "The task said: the same transition, Fade, on every slide. Slides 1, 2 and 4 have Fade. Slide 3 has no star. Which mark is lost?",
             "deck": deck(*pup(F07, F07, None, F07)),
             "options": ["The transitions are consistent", "The transition is Fade", "The words are correct", "The slides are in order"],
             "answer": 0, "explain": "One slide has no transition, so they are not the same on every slide."},
            {"type": "fill", "ask": "Put the steps in the right order.",
             "code": ["1. Choose the [[effect]].", "2. Type the [[Duration]].", "3. Click [[Apply To All]].", "4. Run the [[slide show]]."],
             "extra": ["title", "Reset"], "explain": "Apply To All comes after the effect and the Duration."},
            {"type": "code", "title": "Find the mistake: one slide is different",
             "html": "<p>The task was: <strong>Fade</strong>, <strong>1 second</strong>, on every slide.</p><p>After Apply To All, somebody changed slide 4. Make all the slides the same again.</p>",
             "deck": deck(*[{**s, **mov(*(("fade", 1) if n != 3 else ("push", 1)))} for n, s in enumerate(talk)], tools=MOVE, at=4), "powerpoint": TIP_SAME,
             "hint": "Click slide 1. It is correct: Fade and 1 second. Then click Apply To All.",
             "checks": [trans("Every slide has Fade and 1 second", "fade", 1), same(*talk)],
             "solution": lines(talk, "[Transition of all slides: Fade, 1 second]")},
            {"type": "code", "title": "Your turn: slow and calm",
             "html": "<p>Give the puppet theatre one calm transition.</p><ol><li>Every slide has the transition <strong>Fade</strong>.</li><li>The Duration is <strong>2 seconds</strong> on every slide.</li><li>Run the slide show <strong>from the beginning to the end</strong>.</li><li>Save the file as <strong>puppets</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(*pup(None, ("wipe", 1), None, F07), tools=MOVE, save=SAVE_IN, at=1),
             "hint": "Two slides have a transition already, and they are different. That does not matter: Apply To All replaces them. Choose Fade, type 2, press Enter, then click Apply To All.",
             "checks": [trans("Every slide has Fade and 2 seconds", "fade", 2), chk("show", "You ran the whole slide show", "Run the show from the beginning to the last slide. It {got}."), saved("puppets")],
             "solution": lines(P0, "[Transition of all slides: Fade, 2 seconds]", "[Run the slide show from slide 1]", "[Save as puppets in Paper 2]")},
        ]})

    # ---------- Lesson 5 ----------
    ap = lambda n=1, k="appear", **kw: {"k": k, "n": n, "by": True, **kw}   # noqa: E731
    fair = [FAIR, slide("What you can see", "A robot that waters plants", "A clock made of potatoes", "A bridge of paper"), slide("How to vote", "Look at every project", "Choose the best one", "Put your card in the box"), slide("Thank you", "The winner is on the school website")]
    anim = lambda s, **box: {**s, "mov": {"box": box}}   # noqa: E731
    out.append({
        "id": "the-same-animation-on-every-slide", "title": "The Same Animation on Every Slide",
        "summary": "Animate one list, then copy its animation to another slide with Animation Painter.",
        "steps": [
            {"type": "learn", "title": "The same effect everywhere",
             "html": "<p>The exam says <strong>animation effect</strong>. If the task names two lists, both must move in the same way.</p><!--term--><!--term-->",
             "terms": [term("Animation effect"), term("Animation Painter")], "image": img("animation-painter-two-lists"), "powerpoint": PAINT,
             "cheat": [{"code": "Animations > Animation Painter", "say": "Copy an animation to another object"}]},
            {"type": "learn", "title": "Two words you may see",
             "html": "<p>In these lessons, every animation waits for a click. PowerPoint has two more choices in the Start list of the Animations tab.</p><!--term--><!--term-->",
             "terms": [term("With Previous"), term("After Previous")],
             "after": f"<p>How does one point come at a time? See <a href=\"{BASIC}one-point-at-a-time.html\">One Point at a Time</a> in PowerPoint Basic.</p>"},
            {"type": "quiz", "ask": "The task says: animate the bullets on slides 2 and 3 with a consistent effect. What is right?",
             "options": ["Appear on both lists", "Appear on slide 2, Fly In on slide 3", "Appear on the lists and the titles", "Fade on slide 2 only"],
             "answer": 0, "explain": "Consistent means the same effect on everything that the task names, and on nothing else."},
            {"type": "learn", "title": "Paint an animation",
             "html": "<p>The list on slide 2 has an animation. Copy it to slide 3.</p><p>Try it:</p><ol><li>Click the list on slide 2, then <strong>Animation Painter</strong>.</li><li>Click slide 3 on the left, then click its list.</li><li>Look for the numbers 1, 2 and 3 beside the points.</li></ol>",
             "deck": deck(fair[0], anim(fair[1], body=ap()), fair[2], tools=ANIM, at=2),
             "after": "<p>Animation Painter copies the effect and the way it comes: one point for each click.</p>", "remember": REM[5]},
            {"type": "quiz", "title": "Predict the result", "ask": "The three bullets have the effect Appear, one at a time, on a click. How many clicks show the whole list?",
             "deck": deck(anim(fair[1], body=ap())),
             "options": ["3", "1", "2", "4"],
             "answer": 0, "explain": "Each bullet waits for its own click, and the slide starts with only the title."},
            {"type": "fill", "ask": "Complete the sentences about animations.",
             "code": ["Use the [[same]] effect on", "everything the task names.", "Animation [[Painter]] copies an", "effect. Do not animate", "anything [[else]]."],
             "extra": ["biggest", "Pane"], "explain": "A title that moves too can cost you the mark."},
            {"type": "code", "title": "Find the mistake: too much movement",
             "html": "<p>The task was: animate <strong>only the bullets</strong> on slides 2 and 3 with <strong>Appear</strong>, one at a time.</p><p>Slide 2 is right. On slide 3, the bullets use another effect, and the title moves too. Put slide 3 right.</p>",
             "deck": deck(fair[0], anim(fair[1], body=ap()), anim(fair[2], title={"k": "fly", "n": 1}, body=ap(2, "fly")), fair[3], tools=ANIM, at=3), "powerpoint": TIP_ONLYTHIS,
             "hint": "Click the title of slide 3, then Animation > None. Then click the list and choose Appear, or use Animation Painter from slide 2.",
             "checks": [moving("Only the bullets of slides 2 and 3 appear, one at a time", (2, "body"), (3, "body")), same(*fair)],
             "solution": lines(fair, "[Animate title, slide 3: None]", "[Animate text, slide 3: Appear, By Paragraph]")},
            {"type": "code", "title": "Your turn: two lists, one effect",
             "html": "<p>Nothing moves yet.</p><ol><li>Animate the bullets on <strong>slide 2</strong> with <strong>Fade</strong>, one at a time, on a click.</li><li>Give the bullets on <strong>slide 3</strong> the same animation. Try <strong>Animation Painter</strong>.</li><li>Do not animate anything else.</li><li>Save the file as <strong>science-fair</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(*fair, tools=ANIM, save=SAVE_IN, at=2),
             "hint": "Click the list on slide 2, then Animation > Fade. Click the list again, then Animation Painter. Click slide 3, then its list.",
             "checks": [moving("Only the bullets of slides 2 and 3 have Fade, one at a time", (2, "body"), (3, "body"), is_="fade"), saved("science-fair")],
             "solution": lines(fair, "[Animate text, slide 2: Fade, By Paragraph]", "[Animation Painter: from slide 2 to slide 3]", "[Animate text, slide 3: Fade, By Paragraph]", "[Save as science-fair in Paper 2]")},
        ]})

    # ---------- Lesson 6 ----------
    visit = [WIND, slide("How it works", *BLADES), slide("Bus times", "Leave at 9", "Back at 3"), slide("What we learned", "One tower gives power to many homes", "The hill is very windy"), slide("Thank you", "To the team on the hill")]
    HID = ["show", "hide", "delete"]
    hid = lambda l, *n: [{**s, **({"hidden": True} if i in n else {})} for i, s in enumerate(l, 1)]   # noqa: E731
    out.append({
        "id": "hide-a-slide", "title": "Hide a Slide",
        "summary": "Keep a slide in the file, leave it out of the show, and prove that you did it.",
        "steps": [
            {"type": "learn", "title": "In the file, not in the show",
             "html": "<p>Some slides are only for you, or not for this audience. You do not have to delete them.</p><!--term--><!--term--><!--term-->",
             "terms": [term("Hidden slide"), term("Hide Slide"), term("Unhide Slide")], "image": img("a-hidden-slide"), "powerpoint": HIDE,
             "cheat": [{"code": "Right-click a slide > Hide Slide", "say": "The slide show skips it"}, {"code": "Right-click a slide > Unhide Slide", "say": "Bring it back into the show"}]},
            {"type": "quiz", "ask": "How do you see in the slide list that a slide is hidden?",
             "options": ["There is a line through its number", "Its number is gone", "It is the last one in the list", "It has a star"],
             "answer": 0, "explain": "The slide keeps its number, with a line through it. The star shows that something moves."},
            {"type": "learn", "title": "Hide it and run the show",
             "html": "<p>The bus times were for the class only. Try it:</p><ol><li>Right-click slide 3, then <strong>Hide Slide</strong>. On a phone, tap the slide, then the button <strong>Hide Slide</strong>.</li><li>Run the show from the beginning. After slide 2 comes slide 4.</li><li>Look at the number of the last slide. It is still 5.</li><li>Choose <strong>Unhide Slide</strong> to bring slide 3 back.</li></ol>",
             "deck": deck(*visit, tools=HID, at=3), "remember": REM[6]},
            {"type": "quiz", "title": "Predict the result", "ask": "Slide 3 is hidden. You run the show from the beginning. Which slides do people see?",
             "deck": deck(*hid(visit, 3)),
             "options": ["1, 2, 4 and 5", "1, 2, 3 and 4", "1 and 2 only", "All five slides"],
             "answer": 0, "explain": "The show skips slide 3 and goes on with slide 4."},
            {"type": "fill", "ask": "Complete the sentences about hiding a slide.",
             "code": ["[[Right-click]] the slide.", "Choose [[Hide Slide]].", "The slide stays in the [[file]].", "A line is on its [[number]]."],
             "extra": ["Delete Slide", "title"], "explain": "The line through the number is what your screenshot must show."},
            {"type": "code", "title": "Find the mistake: no evidence",
             "html": "<p>The task was: hide the slide <strong>Bus times</strong> and take a screenshot as evidence.</p><p>Somebody <strong>deleted</strong> the slide, so there is nothing to show. Bring it back with Undo, then hide it.</p>",
             "deck": deck(*[s for i, s in enumerate(visit) if i != 2], history=[visit], tools=HID, at=3), "powerpoint": TIP_HIDE,
             "hint": "Click Undo once. Bus times is back as slide 3. Click it, then Hide Slide.",
             "checks": [chk("slides", "There are five slides again", "There should be 5 slides. Now there are {got}. Click Undo once.", is_=5), hidden("Only the slide Bus times is hidden", 3), same(*visit)],
             "solution": lines(visit, "[Hide slide 3]")},
            {"type": "code", "title": "Your turn: one in, one out",
             "html": "<p>Get this talk ready for parents.</p><ol><li><strong>Hide</strong> the slide with the title <strong>Notes for teachers</strong>.</li><li>The slide <strong>Prices</strong> was hidden by mistake. <strong>Unhide</strong> it.</li><li>Do not delete anything.</li><li>Run the slide show <strong>from the beginning to the end</strong> and look at the slide list. This is where your screenshot would be.</li><li>Save the file as <strong>parents</strong> in the <strong>Paper 2</strong> folder.</li></ol>",
             "deck": deck(DANCE, slide("What children learn", "Rhythm", "Working as a team"), slide("Prices", "First class is free", "Ten classes for the price of eight", hidden=True), slide("Notes for teachers", "Check the music before 5", "Lock the store room"), slide("Join a class", "Beginners: Monday at 5"), tools=HID, save=SAVE_IN, at=1),
             "hint": "Click slide 4, then Hide Slide. Click slide 3: the button now says Unhide Slide.",
             "checks": [hidden("Only the slide Notes for teachers is hidden", 4), chk("slides", "No slide was deleted", "There should be 5 slides. Now there are {got}.", is_=5), chk("show", "You ran the whole slide show", "Run the show from the beginning to the last slide. It {got}."), saved("parents")],
             "solution": lines([DANCE, slide("What children learn", "Rhythm", "Working as a team"), slide("Prices", "First class is free", "Ten classes for the price of eight"), slide("Notes for teachers", "Check the music before 5", "Lock the store room"), slide("Join a class", "Beginners: Monday at 5")], "[Hide slide 4]", "[Unhide slide 3]", "[Run the slide show from slide 1]", "[Save as parents in Paper 2]")},
        ]})

    # ---------- Lesson 7 ----------
    out.append({
        "id": "section-5-quiz-and-exam-task", "title": "Section 5 Quiz and Exam Task",
        "summary": "Check what you know, then do an exam-style task: sound, video and movement for a marble run museum.",
        "steps": [
            {"type": "learn", "title": "What you can do now",
             "html": "<p>You have finished the first six lessons of this section. Now you can:</p><ul><li>tell a still image, an animated image and a video apart</li><li>insert a video or a sound and choose how it starts</li><li>put an audio icon in a good place</li><li>give every slide the same transition</li><li>copy an animation to another list</li><li>hide a slide and show the evidence</li></ul><p>This lesson has a short quiz and an exam-style task. You can open the cheat sheet at any time.</p>"},
            {"type": "quiz", "ask": "The task asks for an animated image. Which file do you insert?",
             "options": ["wheel.gif", "wheel.png", "wheel.mp3", "wheel.jpg"],
             "answer": 0, "explain": "A .gif can move. A .png and a .jpg are still images, and an .mp3 is a sound."},
            {"type": "quiz", "ask": "A video must start only when you click the video itself. Which Start setting is it?",
             "options": ["When Clicked On", "In Click Sequence", "Automatically", "After Previous"],
             "answer": 0, "explain": "In Click Sequence starts at a click anywhere. When Clicked On needs a click on the video."},
            {"type": "quiz", "ask": "You may hide the audio icon when the sound starts automatically.", "options": ["True", "False"], "answer": 0,
             "explain": "True. The sound starts by itself, so nobody needs the icon."},
            {"type": "quiz", "ask": "Apply To All gives the other slides only the effect, not the Duration.", "options": ["True", "False"], "answer": 1,
             "explain": "False. It copies the Duration too. So set the Duration before you click Apply To All."},
            {"type": "quiz", "ask": "What does Animation Painter copy?",
             "options": ["The animation of an object", "The colours of a slide", "The transition of a slide", "The words of a list"],
             "answer": 0, "explain": "Click the object with the animation, click Animation Painter, then click the other object."},
            {"type": "quiz", "ask": "A file has 7 slides. You hide slide 4. What is the number of the last slide?",
             "options": ["7", "6", "4", "3"],
             "answer": 0, "explain": "A hidden slide stays in the file and keeps its number, so nothing changes for the others."},
            {"type": "quiz", "ask": "Which screenshot is the best evidence for a hidden slide?",
             "options": ["The slide list, with a line through the number", "The slide show at that slide", "The slide itself, very big", "The Save As box"],
             "answer": 0, "explain": "The line through the number is the proof that the slide is hidden."},
            {"type": "quiz", "title": "Which mark is lost?", "ask": "The task said: animate the bullets on slide 1 with Appear, one at a time. Put the audio icon in the bottom right corner. Hide slide 2. Look at the finished slides. Which mark is lost?",
             "deck": deck({**slide("Find the beat", *STEPS, pics=[pic("drumbeat", 6, 6.6, 2.2, 2.2, alt="A drum beat")]), "mov": {"box": {"body": ap()}}}, slide("Notes for teachers", "Check the music before 5", hidden=True)),
             "options": ["The place of the audio icon", "The hidden slide", "The number of slides", "The words of the bullets"],
             "answer": 0, "explain": "The icon covers the bullets. It should be in the bottom right corner."},
            {"type": "fill", "ask": "Complete the checks before you save.",
             "code": ["Run the [[slide show]] once.", "Does each clip [[start]]", "as the task says?", "Is the hidden slide still in", "the [[slide list]]?"],
             "extra": ["Format pane", "print"], "explain": "The slide show is the only place where you can test sound, video and movement."},
            {"type": "code", "project": True, "title": "Exam task: Clatter Lane Marble Run Museum",
             "html": "<p>You are helping a small museum of marble runs to finish its slides. The six slides are already imported. A real paper has much less movement than this: here you practise all of it at once.</p>"
                     "<ol><li>Slide 2: insert the video clip <strong>marble-run.mp4</strong> to the right of the bullets. It must not cover any words. [1]</li><li>The video must start <strong>automatically</strong>. [1]</li><li>Slide 3: insert the audio clip <strong>finish-bell.mp3</strong>. [1] Put its icon in the <strong>bottom right corner</strong> of the slide, and make it start only <strong>when it is clicked on</strong>. [1]</li>"
                     "<li>Slide 6: insert the animated image <strong>spinning-wheel.gif</strong> to the right of the bullets. Make it <strong>5 cm high</strong> and keep its aspect ratio. [1] Give it this alternative text: <strong>A wheel with marbles spinning</strong> [1]</li><li>Give every slide the same transition, <strong>Fade</strong> [1], with a duration of <strong>1 second</strong> [1].</li>"
                     "<li>Slides 4 and 6 only: animate the <strong>bullets</strong> with the <strong>Appear</strong> effect [1]. The bullets must appear <strong>one at a time</strong>, on a click [1].</li><li><strong>Hide</strong> the slide with the title <strong>Staff rota</strong>. Take a screenshot as evidence. [1]</li><li>Save as <strong>marble-museum</strong> in the <strong>Paper 2</strong> folder.</li></ol><p>11 marks. This page cannot check a screenshot. Look at the slide list yourself: the line through the 5 must be easy to see.</p>",
             "powerpoint": TIP_LAST,
             "deck": deck(*MARBLE, tools=["show", "pic", "video", "audio", "playback", "exact", "alt", "transitions", "animations", "anpaint", "hide", "delete"], pics=["wheelstill", "spinningwheel"], media=["marblerun", "windturbine", "finishbell", "drumbeat"], save=SAVE_IN, at=2),
             "hint": "Go through the slides in order. For the corner, type 30.5 and 15.8 in Size & Position. For the transition, choose Fade, type 1, press Enter, then Apply To All. Save at the end: if you change something after saving, save it again.",
             "checks": [media("Slide 2: the video is to the right of the bullets", 2, "marblerun", "The video", side="right"), tidy(2), media("Slide 2: the video starts automatically", 2, "marblerun", "The video", start="auto"), media("Slide 3: the sound is in the bottom right corner", 3, "finishbell", "The sound", corner="br"), media("Slide 3: it starts when it is clicked on", 3, "finishbell", "The sound", start="click"),
                        media("Slide 6: the animated image is to the right of the bullets", 6, "spinningwheel", "The animated image", side="right"), tidy(6), exact("Slide 6: it is 5 cm high and not stretched", 6, {"pic": "spinningwheel"}, h=5, w=4.17), {**chk("alttext", "Slide 6: the alt text is as in the task", "The picture {got}.", slide=6, of={"pic": "spinningwheel"}), "is": "A wheel with marbles spinning"},
                        chk("transition", "Every slide has the transition Fade", "{got}.", is_=["fade"]), chk("transition", "The duration is 1 second on every slide", "{got}.", min=1, max=1), moving("Only the bullets of slides 4 and 6 appear, one at a time", (4, "body"), (6, "body")), hidden("The slide Staff rota is hidden, and no other slide", 5), same(*MARBLE), saved("marble-museum")],
             "solution": lines(MARBLE, *MARBLE_STEPS, "[Save as marble-museum in Paper 2]")},
            {"type": "learn", "title": "Now try it in PowerPoint", "practice": True,
             "html": "<p>Do the same task in the real program.</p><ol><li>Download the practice file and the three media files. Put them in one folder. Open the practice file in PowerPoint. If a yellow bar says <strong>Protected View</strong>, click <strong>Enable Editing</strong>.</li><li>Use <strong>Insert</strong> &gt; <strong>Video</strong> &gt; <strong>This Device</strong> and <strong>Insert</strong> &gt; <strong>Audio</strong> &gt; <strong>Audio on My PC</strong>. Set <strong>Start</strong> on the <strong>Playback</strong> tab.</li>"
                     "<li>Insert the .gif with <strong>Insert</strong> &gt; <strong>Pictures</strong>. Type the height on the <strong>Picture Format</strong> tab.</li><li>Do the transitions and the animations. Then right-click slide 5 and hide it.</li><li>Take a screenshot of the slide list. On Windows, press <kbd>Windows</kbd> + <kbd>Shift</kbd> + <kbd>S</kbd>.</li><li>Run the slide show, then save the file as <strong>marble-museum-finished</strong>.</li></ol>",
             "after": "<p>Compare your slides with the model answer. Run its slide show too.</p>"},
        ]})
    return out


POS = [1, 3, 0, 2, 3, 1, 2, 0]   # where the right answer goes (0 = A) in each question with four options


def main():
    data = {"lessons": lessons()}
    k = 0
    for les in data["lessons"]:
        for st in les["steps"]:
            if st["type"] == "quiz" and len(st["options"]) == 4:
                st["pos"] = POS[k % len(POS)]
                k += 1
    (PC / "section-5.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    steps = [s for les in data["lessons"] for s in les["steps"]]
    print("wrote section-5.json:", len(data["lessons"]), "lessons,", len(steps), "steps,", sum(s["type"] == "code" for s in steps), "tasks")


if __name__ == "__main__":
    main()
