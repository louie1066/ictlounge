"""Builds content/powerpoint-igcse/notes-5.json (PowerPoint for IGCSE ICT, Section 5 notes). Run: python3 scripts/make_powerpoint_igcse_notes5.py
Each practice task has starting slides and finished slides; scripts/test_powerpoint_tasks.js compares them. Clips and hidden slides: part 5 at the top of js/powerpoint-igcse.js."""
import json

from make_powerpoint_igcse_section5 import (ANIM, AUDIO, BLADES, COCOA, CUP, DANCE, GIF, HIDE, MOVE, PAINT, PC, PUPPET, REM, SHOWS, STAGE, STEAM, STEPS, T, TIP_HIDE, TIP_ICON, TIP_ONLYTHIS, TIP_SAME, TIP_START, TIP_TYPE, TRAIN, TRANS, VIDEO, WIND,
                                            beside, box2, deck, first, img, mov, pic, slide)


def terms(*w):
    return [{"term": x, "say": T[x]} for x in w]


def task(level, title, html, starter, solution, explain):   # solution: a finished deck
    return {"level": level, "title": title, "task": html, "starter": starter, "solution": solution, "explain": explain}


PICS = ["hotchocolate", "chocolatestill", "spinningwheel", "wheelstill"]
cup = lambda name="hotchocolate", **kw: box2(name, w=10.08, ratio=1.2, **kw)   # noqa: E731
sound = lambda name, x=30.5, y=15.8, **kw: pic(name, x, y, 2.2, 2.2, **kw)   # noqa: E731
ap = lambda n=1, k="appear": {"k": k, "n": n, "by": True}   # noqa: E731
anim = lambda s, **b: {**s, "mov": {"box": b}}   # noqa: E731
CLUB = [first("Lunch Clubs", "Pick one for this term"), slide("Clubs on Monday", "Chess", "Knitting"), slide("Clubs on Friday", "Drama", "Table tennis")]

C = []
C.append({
    "id": "three-kinds", "lesson": "still-animated-or-video", "title": "Still, animated or video?",
    "intro": "<p>The exam uses three names. The ending of the file name tells you which one you have:</p><ul><li><strong>Still image:</strong> .png or .jpg</li><li><strong>Animated image:</strong> most of them are .gif</li><li><strong>Video clip:</strong> .mp4</li></ul><p>A .gif stands still while you edit. Run the slide show to see it move.</p>",
    "terms": terms("Still image", "Animated image", ".gif", "Video clip"),
    "steps": ["Read the name and the ending of the file in the task.", "Click the slide.", "Choose <strong>Insert</strong> &gt; <strong>Pictures</strong> &gt; <strong>This Device</strong> and pick the file.", "Put it where the task says.", "Run the slide show to see it move."],
    "powerpoint": GIF, "excel": TIP_TYPE, "images": [img("still-animated-video")],
    "example": {"title": "The same cup, two files", "intro": "<p>Click <strong>Pictures</strong> and insert <strong>hot-chocolate.gif</strong>. Then click <strong>From Beginning</strong>.</p>", "deck": deck(beside("What makes it so good?", *CUP), tools=SHOWS[:2] + ["size", "alt"], pics=PICS[:2]),
                "explain": ["The picture goes into the empty box.", "It stands still while you edit.", "In the slide show, the steam moves."]},
    "mistakes": [{"wrong": "Inserting the .png because it looks the same", "why": "A .png never moves.", "right": "Choose the file that ends in .gif"}],
    "practice": [
        task("Easy", "Warm it up", "<p>Insert the <strong>animated image</strong> of the cup in the empty box.</p>", deck(COCOA, beside("Our best drink", *CUP), tools=SHOWS[:2] + ["size", "alt"], pics=PICS, at=2), deck(COCOA, beside("Our best drink", *CUP, pics=[cup()])), "<p>The file is hot-chocolate.gif.</p>"),
        task("Medium", "Swap the file", "<p>The wheel does not move. Delete it and insert the animated image. Alt text: <strong>A turning wheel</strong></p>", deck(beside("The balance wheel", "It turns for ten minutes", pics=[cup("wheelstill")]), tools=SHOWS[:2] + ["size", "alt"], pics=PICS), deck(beside("The balance wheel", "It turns for ten minutes", pics=[cup("spinningwheel", alt="A turning wheel")])), "<p>Delete the .png first. Then the box is empty, and the .gif goes into it.</p>")],
    "remember": REM[1]})
C.append({
    "id": "video", "lesson": "insert-a-video-clip", "title": "A video clip",
    "intro": "<p>A video goes on a slide like a picture. The <strong>Start</strong> setting on the Playback tab decides when it plays:</p><ul><li><strong>Automatically:</strong> by itself.</li><li><strong>When Clicked On:</strong> a click on the video.</li><li><strong>In Click Sequence:</strong> a click anywhere. A new video has this one.</li></ul>",
    "terms": terms(".mp4", "Playback tab", "Automatically", "When Clicked On", "In Click Sequence"),
    "steps": ["Choose <strong>Insert</strong> &gt; <strong>Video</strong> &gt; <strong>This Device</strong>.", "Resize the video from a corner, or type its size.", "Put it where it covers no words.", "Click the <strong>Playback</strong> tab and set <strong>Start</strong>.", "Run the slide show and test it."],
    "powerpoint": VIDEO, "excel": TIP_START, "images": [img("how-a-video-starts")],
    "example": {"title": "Click, or no click?", "intro": "<p>Click the video, then <strong>Start</strong>. Choose <strong>Automatically</strong> and run the show from this slide.</p>", "deck": deck(beside("Come to the show", *STAGE, pics=[box2("puppetshow", alt="A puppet theatre with two puppets")]), tools=SHOWS, media=["puppetshow"]),
                "explain": ["The number 1 on the slide means: it waits for the first click.", "With Automatically, the number goes away.", "With When Clicked On, you must click the video."]},
    "mistakes": [{"wrong": "Leaving the setting In Click Sequence when the task says automatically", "why": "The video waits for a click.", "right": "Set Start, then test it in the slide show"}],
    "practice": [
        task("Easy", "By itself", "<p>The video must start <strong>automatically</strong>.</p>", deck(beside("How it works", *BLADES, pics=[box2("windturbine", alt="Wind turbines")]), tools=SHOWS), deck(beside("How it works", *BLADES, pics=[box2("windturbine", start="auto", alt="Wind turbines")])), "<p>Click the video, then Start.</p>"),
        task("Medium", "In its box", "<p>Insert <strong>wind-turbine.mp4</strong> in the empty box. It must start <strong>when it is clicked on</strong>.</p>", deck(WIND, beside("How it works", *BLADES), tools=SHOWS, at=2), deck(WIND, beside("How it works", *BLADES, pics=[box2("windturbine", start="click")])), "<p>In the show, click the video itself. A click on the words goes to the next slide.</p>")],
    "remember": REM[2]})
C.append({
    "id": "audio", "lesson": "insert-an-audio-clip", "title": "An audio clip",
    "intro": "<p>A sound shows a small speaker on the slide: the audio icon. Put it in an empty corner. You can hide it during the show, but only if the sound starts by itself.</p>",
    "terms": terms("Audio clip", ".mp3", "Audio icon", "Hide During Show", "Play in Background"),
    "steps": ["Choose <strong>Insert</strong> &gt; <strong>Audio</strong> &gt; <strong>Audio on My PC</strong>.", "Move the icon to a place with no words.", "Click the <strong>Playback</strong> tab and set <strong>Start</strong>.", "Tick <strong>Hide During Show</strong> only if the sound starts automatically.", "Test it in the slide show."],
    "powerpoint": AUDIO, "excel": TIP_ICON, "images": [img("place-for-the-audio-icon")],
    "example": {"title": "The whistle", "intro": "<p>Run the show from this slide. Click <strong>Sound on</strong>, then click the Play button on the icon.</p>", "deck": deck(slide("The old steam train", *STEAM, pics=[sound("trainwhistle", st="click", alt="The sound of a train whistle")]), tools=SHOWS),
                "explain": ["The sound waits for a click on its icon.", "So the icon must show in the slide show.", "The icon is in a corner and covers no words."]},
    "mistakes": [{"wrong": "Hiding the icon of a sound that starts when it is clicked on", "why": "There is nothing to click on in the show.", "right": "Show the icon, or let the sound start automatically"}],
    "practice": [
        task("Easy", "Show it again", "<p>The sound starts when it is clicked on. <strong>Show</strong> its icon in the slide show again.</p>", deck(slide("Find the beat", *STEPS, pics=[sound("drumbeat", st="click", hs=True)]), tools=SHOWS), deck(slide("Find the beat", *STEPS, pics=[sound("drumbeat", st="click")])), "<p>Click the speaker, then turn Hide During Show off.</p>"),
        task("Medium", "In the corner", "<p>Put the icon <strong>30.5 cm</strong> from the left and <strong>15.8 cm</strong> from the top. The sound starts <strong>automatically</strong>, and the icon is <strong>hidden</strong> during the show.</p>", deck(DANCE, slide("Find the beat", *STEPS, pics=[sound("drumbeat", 6, 6)]), tools=SHOWS, at=2), deck(DANCE, slide("Find the beat", *STEPS, pics=[sound("drumbeat", st="auto", hs=True)])), "<p>Type both numbers in Size &amp; Position.</p>")],
    "remember": REM[3]})
C.append({
    "id": "transitions", "lesson": "the-same-transition-on-every-slide", "title": "The same transition everywhere",
    "intro": "<p>The syllabus asks for consistent transitions. That means one effect and one Duration for the whole presentation.</p>",
    "terms": terms("Consistent transitions"),
    "steps": ["Click any slide.", "Choose the effect on the <strong>Transitions</strong> tab.", "Type the <strong>Duration</strong> and press <kbd>Enter</kbd>.", "Click <strong>Apply To All</strong>.", "Look for a star at every slide in the list."],
    "powerpoint": TRANS, "excel": TIP_SAME, "images": [img("set-once-apply-to-all")],
    "example": {"title": "One slide is different", "intro": "<p>Click slide 1, then <strong>Apply To All</strong>. Then click slide 2 and look at its Duration.</p>", "deck": deck({**PUPPET, **mov("fade", 1.5)}, {**slide("This month", "The lost sock"), **mov("push", 3, to="left")}, {**slide("Find us", "Behind the library"), **mov("fade", 1.5)}, tools=MOVE),
                "explain": ["Slide 2 had another effect.", "Apply To All replaced it.", "The Duration is the same now too."]},
    "mistakes": [{"wrong": "Changing the Duration after Apply To All", "why": "Only the slide that is open changes.", "right": "Click Apply To All again as the last step"}],
    "practice": [
        task("Easy", "Share it", "<p>Slide 1 is right: Fade, 1 second. Give it to <strong>every slide</strong>.</p>", deck({**CLUB[0], **mov("fade", 1)}, *CLUB[1:], tools=MOVE), deck(*[{**s, **mov("fade", 1)} for s in CLUB]), "<p>One click on Apply To All.</p>"),
        task("Medium", "A slow fade", "<p>Every slide: <strong>Fade</strong>, <strong>1.5 seconds</strong>.</p>", deck({**CLUB[0], **mov("wipe", 1, to="right")}, CLUB[1], {**CLUB[2], **mov("fade", 0.7)}, tools=MOVE), deck(*[{**s, **mov("fade", 1.5)} for s in CLUB]), "<p>First Fade, then 1.5, then Apply To All.</p>")],
    "remember": REM[4]})
C.append({
    "id": "animations", "lesson": "the-same-animation-on-every-slide", "title": "The same animation on the lists",
    "intro": "<p>If a task names two lists, give them the same effect and the same settings. <strong>Animation Painter</strong> copies both. Nothing else moves.</p>",
    "terms": terms("Animation effect", "Animation Painter", "With Previous", "After Previous"),
    "steps": ["Animate the first list.", "Click it again, then click <strong>Animation Painter</strong>.", "Go to the other slide.", "Click the other list.", "Check that no title and no picture has a number."],
    "powerpoint": PAINT, "excel": TIP_ONLYTHIS, "images": [img("animation-painter-two-lists")],
    "example": {"title": "From Monday to Friday", "intro": "<p>Click the list on slide 2, then <strong>Animation Painter</strong>. Click slide 3, then its list.</p>", "deck": deck(CLUB[0], anim(CLUB[1], body=ap(k="fade")), CLUB[2], tools=ANIM, at=2),
                "explain": ["Both lists have Fade now.", "Each point waits for a click.", "The titles do not move."]},
    "mistakes": [{"wrong": "Choosing a new effect for each slide", "why": "The effects are not consistent.", "right": "Use one effect for all the lists"}],
    "practice": [
        task("Easy", "Stop the title", "<p>The task was: only the bullets move. Take the animation of the <strong>title</strong> away.</p>", deck(anim(CLUB[1], title={"k": "fly", "n": 1}, body=ap(2)), tools=ANIM), deck(anim(CLUB[1], body=ap())), "<p>Click the title, then Animation &gt; None.</p>"),
        task("Medium", "Copy it", "<p>Give the list on slide 3 the same animation as the list on slide 2.</p>", deck(CLUB[0], anim(CLUB[1], body=ap()), CLUB[2], tools=ANIM, at=2), deck(CLUB[0], anim(CLUB[1], body=ap()), anim(CLUB[2], body=ap())), "<p>Use Animation Painter, or choose Appear again.</p>")],
    "remember": REM[5]})
C.append({
    "id": "hidden-slides", "lesson": "hide-a-slide", "title": "Hidden slides",
    "intro": "<p>A hidden slide stays in the file and keeps its number. The slide show skips it. The line through the number is your evidence.</p>",
    "terms": terms("Hidden slide", "Hide Slide", "Unhide Slide"),
    "steps": ["Find the slide with the title from the task.", "Right-click it in the slide list.", "Click <strong>Hide Slide</strong>.", "Look for the line through its number.", "Take a screenshot of the slide list.", "Run the slide show to check that it is skipped."],
    "powerpoint": HIDE, "excel": TIP_HIDE, "images": [img("a-hidden-slide")],
    "example": {"title": "Skip the bus times", "intro": "<p>Slide 2 is hidden. Run the show from the beginning. Then <strong>unhide</strong> it and run the show again.</p>", "deck": deck(WIND, slide("Bus times", "Leave at 9", "Back at 3", hidden=True), slide("How it works", *BLADES), tools=["show", "hide"]),
                "explain": ["The first show goes from slide 1 to slide 3.", "The counter says 3 of 3, because the slide is still in the file.", "After Unhide Slide, you see all three."]},
    "mistakes": [{"wrong": "Deleting the slide", "why": "There is nothing to show as evidence, and the words are lost.", "right": "Right-click, then Hide Slide"}],
    "practice": [
        task("Easy", "Not for visitors", "<p>Hide the slide <strong>Staff meeting</strong>.</p>", deck(TRAIN, slide("The old steam train", *STEAM), slide("Staff meeting", "Tuesday at 8"), tools=["show", "hide"]), deck(TRAIN, slide("The old steam train", *STEAM), slide("Staff meeting", "Tuesday at 8", hidden=True)), "<p>Slide 3 has a line through its number now.</p>"),
        task("Medium", "The wrong one", "<p>The task was: hide <strong>Clubs on Friday</strong>. The wrong slide is hidden. Put it right.</p>", deck(CLUB[0], {**CLUB[1], "hidden": True}, CLUB[2], tools=["show", "hide"]), deck(CLUB[0], CLUB[1], {**CLUB[2], "hidden": True}), "<p>Unhide slide 2, then hide slide 3.</p>")],
    "remember": REM[6]})

(PC / "notes-5.json").write_text(json.dumps({
    "title": "Section 5 Notes: Sound, Video and Movement",
    "summary": "Detailed notes for PowerPoint for IGCSE ICT Section 5: still and animated images, video clips, audio clips, consistent transitions, Animation Painter and hidden slides, with diagrams, slides to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-5.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
