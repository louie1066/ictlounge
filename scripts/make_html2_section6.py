"""Builds content/html-course-2/section-6.json (HTML and CSS Advanced, Section 6 Sound, Video and Embeds). Run: python3 scripts/make_html2_section6.py
Diagrams come from scripts/make_html2_diagrams.py (section_6). Notes: scripts/make_html2_notes6.py reuses T, ALT, REM, C2, L and page from here.
Sample media (made by scripts/make_html2_media.py): chime.mp3, ball.mp4, ball-poster.png, ball.vtt. The iframe lesson shows sample-page.html.
No Exam corner in this section (Mark, 18 Dec 2026: the courses are for anyone, not only IGCSE students)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_html2_section2 import C2, VALID, img, L, page, rule, shows   # noqa: E402
from make_html2_section3 import cnt, attr, lacks, has, NO_STYLE_ATTR   # noqa: E402
from make_html2_section4 import atleast, atmost   # noqa: E402

PICS = Path(__file__).resolve().parent.parent / "images" / "html-course-2"


def alt_of(name):
    """The longer alt text is the <title> of the diagram, so the two always match."""
    return re.search(r"<title>(.*?)</title>", (PICS / f"{name}.svg").read_text(encoding="utf-8"), re.S).group(1)


ALT = {"audio": alt_of("html2-media-audio"), "video": alt_of("html2-media-video"), "autoplay": alt_of("html2-media-autoplay"),
       "ratio": alt_of("html2-media-ratio"), "fallback": alt_of("html2-media-fallback"), "iframe": alt_of("html2-media-iframe")}


def present(selector, name, label, fail):
    """attr check with no value: the attribute only has to be there (controls, autoplay, muted, loop)."""
    return {"type": "attr", "selector": selector, "name": name, "label": label, "fail": fail}


def has_attr(selector, name, contains, label, fail):
    return {"type": "attr", "selector": selector, "name": name, "contains": contains, "label": label, "fail": fail}


# Words between the video tags, after any track or source tags: the fallback text
FALLBACK = has("<video\\b[^>]*>(?:\\s*<(?:source|track)\\b[^>]*>)*\\s*[^<\\s][^<]*</video>", "The video has fallback text",
               "Write some words between <code>&lt;video&gt;</code> and <code>&lt;/video&gt;</code>, after the track tag, such as <code>Your browser cannot play this video.</code>")

T = {
    "audio": {"word": "audio", "say": "Adds a sound player to the page. It plays a sound file such as an mp3.", "eg": "<audio src=\"chime.mp3\" controls></audio>", "mark": "<audio"},
    "controls": {"word": "controls", "say": "Shows the play and pause buttons, the bar and the volume. Without it you cannot see the player.", "eg": "<audio src=\"chime.mp3\" controls></audio>", "mark": "controls"},
    "video": {"word": "video", "say": "Adds a video player to the page. It plays a video file such as an mp4.", "eg": "<video src=\"ball.mp4\" controls></video>", "mark": "<video"},
    "poster": {"word": "poster", "say": "A picture that shows before the video starts, like the cover of a film.", "eg": "<video src=\"ball.mp4\" poster=\"ball-poster.png\" controls></video>", "mark": "poster=\"ball-poster.png\""},
    "autoplay": {"word": "autoplay", "say": "Starts playing as soon as the page opens. Browsers only allow it when the sound is off.", "eg": "<video src=\"ball.mp4\" autoplay muted></video>", "mark": "autoplay"},
    "muted": {"word": "muted", "say": "Plays with the sound turned off.", "eg": "<video src=\"ball.mp4\" autoplay muted></video>", "mark": "muted"},
    "loop": {"word": "loop", "say": "Plays again from the start when it ends.", "eg": "<audio src=\"chime.mp3\" controls loop></audio>", "mark": "loop"},
    "aspect-ratio": {"word": "aspect-ratio", "say": "The shape of a box: its width compared with its height. 16 / 9 is wide.", "eg": "video { aspect-ratio: 16 / 9; }", "mark": "16 / 9"},
    "Fallback text": {"word": "Fallback text", "say": "Words between the tags that show when the browser cannot play the file.", "eg": "<video src=\"ball.mp4\">Your browser cannot play this video.</video>", "mark": "Your browser cannot play this video."},
    "track": {"word": "track", "say": "Adds a captions file to a video, so the words can be read.", "eg": "<track kind=\"captions\" src=\"ball.vtt\">", "mark": "kind=\"captions\""},
    "iframe": {"word": "iframe", "say": "Shows another web page inside a box on your page.", "eg": "<iframe src=\"sample-page.html\" title=\"A sample page\"></iframe>", "mark": "<iframe"},
    "title": {"word": "title (on an iframe)", "say": "A short description of the box. A screen reader reads it out.", "eg": "<iframe src=\"sample-page.html\" title=\"A sample page\"></iframe>", "mark": "title=\"A sample page\""},
}

REM = {
    1: ["<code>&lt;audio&gt;</code> plays a sound file.", "Add <code>controls</code> or the player stays hidden."],
    2: ["<code>&lt;video&gt;</code> plays a video file.", "Add <code>controls</code>, and <code>poster</code> to show a picture before it starts."],
    3: ["Browsers only autoplay a video that is <code>muted</code>.", "<code>loop</code> plays it again when it ends."],
    4: ["Set the width in CSS and keep the shape with <code>aspect-ratio</code>, so the video is not squashed or stretched."],
    5: ["Put fallback text between the tags, and add a <code>&lt;track&gt;</code> so people who cannot hear can read the words."],
    6: ["<code>&lt;iframe&gt;</code> shows another page in a box.", "Always give it a <code>title</code>. Some sites do not allow it."],
    7: ["Use <code>audio</code> and <code>video</code> with <code>controls</code>. Add <code>poster</code>, <code>muted</code>, <code>loop</code>, fallback text and a <code>track</code> when you need them.",
        "Use <code>iframe</code> with a <code>title</code> to show another page."],
}

BODY = ["<h1>My sound</h1>"]
lessons = []

# ---------- Lesson 1: audio ----------
lessons.append({"id": "sound-audio", "title": "Sound: the audio Tag",
 "summary": "Add a sound player to a page with the audio tag, and show its play button with the controls attribute.",
 "steps": [
  {"type": "learn", "title": "A sound player",
   "html": "<p>You can put sound on a page. The <strong>audio</strong> tag adds a sound player. Its <code>src</code> attribute holds the name of the sound file, just as it does for a picture. A short sound file here is <code>chime.mp3</code>, a chime that lasts two seconds.</p><!--term-->"
           "<p>The player needs one more thing. The <strong>controls</strong> attribute shows the play and pause buttons, the bar and the volume. Without it, the player is hidden and the page looks empty. Look at the picture.</p><!--term-->",
   "terms": [T["audio"], T["controls"]],
   "image": img("html2-media-audio", ALT["audio"]),
   "code": ["<h1>My sound</h1>", "<audio src=\"chime.mp3\" controls></audio>"],
   "after": "<ul><li>Try it. Press Run, then press the play button in the player to hear the chime.</li><li>Delete the word <code>controls</code> and press Run. The player disappears.</li><li><code>controls</code> is an attribute with no value. You just write the word.</li></ul>",
   "cheat": [{"code": "<audio src=\"chime.mp3\" controls></audio>", "say": "A sound player with its buttons."}]},
  {"type": "quiz", "ask": "Which tag adds a sound player to a page?",
   "options": ["audio", "sound", "music", "play"], "answer": 0,
   "explain": "The audio tag adds a sound player. There is no sound, music or play tag in HTML."},
  {"type": "quiz", "ask": "True or false? An audio tag without the <code>controls</code> attribute shows a play button.",
   "options": ["True", "False"], "answer": 1,
   "explain": "Without controls the player is hidden, so the visitor has no way to press play. Always add controls."},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows. Choose your answer, then run it to check.",
   "code": ["<h1>Chime</h1>", "<audio src=\"chime.mp3\"></audio>", "<p>Press play.</p>"],
   "options": ["A heading and a paragraph, but no player", "A heading, a player and a paragraph", "A heading and a player only", "An error message"], "answer": 0,
   "explain": "There is no controls attribute, so the player is hidden. The visitor sees the heading and the text, and cannot play the sound.",
   "remember": REM[1]},
  {"type": "fill", "ask": "Complete the tag so the page has a sound player with buttons.",
   "code": L("<[[audio]] [[src]]=\"chime.mp3\" [[controls]]></audio>"),
   "extra": ["sound", "source", "play"],
   "explain": "audio is the player. src holds the name of the sound file. controls shows the buttons."},
  {"type": "code", "title": "Spot the bug: no player",
   "html": "<p>The page should show a sound player, but you cannot see one. Add the attribute that shows the buttons.</p>",
   "starter": ["<h1>My sound</h1>", "<audio src=\"chime.mp3\"></audio>"],
   "hint": "Write the word controls inside the audio tag, after the src.",
   "checks": [present("audio", "controls", "The audio tag has controls", "Add the word <code>controls</code> inside the <code>audio</code> tag, for example <code>&lt;audio src=\"chime.mp3\" controls&gt;</code>."), VALID],
   "solution": ["<h1>My sound</h1>", "<audio src=\"chime.mp3\" controls></audio>"]},
  {"type": "code", "title": "Your turn: a welcome sound",
   "html": "<p>Make a page with:</p><ul><li>A heading: <code>Welcome</code>.</li><li>An <strong>audio</strong> player that plays <code>chime.mp3</code>, with its <strong>controls</strong>.</li><li>A paragraph that says <code>Press play to hear the chime.</code></li></ul>",
   "starter": ["<!-- Write your page here -->"],
   "hint": "Write <h1>Welcome</h1>, then <audio src=\"chime.mp3\" controls></audio>, then the paragraph.",
   "checks": [cnt("h1", "There is a heading", "Add an <code>&lt;h1&gt;</code> heading.", min=1),
              has_attr("audio", "src", "chime.mp3", "The audio plays chime.mp3", "Add <code>src=\"chime.mp3\"</code> to the audio tag."),
              present("audio", "controls", "The audio tag has controls", "Add the word <code>controls</code> inside the audio tag."),
              cnt("p", "There is a paragraph", "Add a paragraph with <code>&lt;p&gt;</code>.", min=1), VALID],
   "solution": ["<h1>Welcome</h1>", "<audio src=\"chime.mp3\" controls></audio>", "<p>Press play to hear the chime.</p>"]},
 ]})

# ---------- Lesson 2: video ----------
lessons.append({"id": "video-tag", "title": "Video: the video Tag",
 "summary": "Add a video player with the video tag, show its buttons with controls, and show a picture first with poster.",
 "steps": [
  {"type": "learn", "title": "A video player",
   "html": "<p>The <strong>video</strong> tag works like the audio tag. Write the name of the video file in <code>src</code> and add <code>controls</code>. A short video here is <code>ball.mp4</code>, four seconds of an orange ball that bounces on the grass. It has sound too.</p><!--term-->"
           "<p>Before you press play, the video shows its first frame, or a black box. The <strong>poster</strong> attribute lets you choose a picture to show instead, like the cover of a film. Write the name of a picture file. Look at the picture.</p><!--term-->",
   "terms": [T["video"], T["poster"]],
   "image": img("html2-media-video", ALT["video"]),
   "code": ["<h1>Bouncing ball</h1>", "<video src=\"ball.mp4\" poster=\"ball-poster.png\" controls></video>"],
   "after": "<ul><li>Try it. The poster picture shows first. Press play to watch the ball bounce.</li><li>Delete <code>poster=\"ball-poster.png\"</code> and press Run. The video shows its own first frame.</li><li>The video file and the poster are two different files.</li></ul>",
   "cheat": [{"code": "<video src=\"ball.mp4\" poster=\"ball-poster.png\" controls></video>", "say": "A video player with a cover picture."}]},
  {"type": "quiz", "ask": "What does the <code>poster</code> attribute do?",
   "options": ["It shows a picture before the video starts", "It makes the video louder", "It makes the video play again and again", "It adds captions to the video"], "answer": 0,
   "explain": "A poster is a picture shown before the video plays, like the cover of a film."},
  {"type": "quiz", "ask": "True or false? The audio tag and the video tag both need <code>controls</code> so the visitor can press play.",
   "options": ["True", "False"], "answer": 0,
   "explain": "Both players are hidden or hard to use without controls. Add the word controls to the audio tag and to the video tag."},
  {"type": "quiz", "predict": True, "ask": "Predict what this page shows before you press play. Choose your answer, then run it to check.",
   "code": ["<video src=\"ball.mp4\" poster=\"ball-poster.png\" controls></video>"],
   "options": ["The poster picture, with player buttons under it", "A black box with no buttons", "Nothing at all", "The video already playing"], "answer": 0,
   "explain": "The poster is the picture shown first. The controls attribute adds the buttons.",
   "remember": REM[2]},
  {"type": "fill", "ask": "Complete the tag so the video shows the cover picture and the buttons.",
   "code": L("<[[video]] src=\"ball.mp4\" [[poster]]=\"ball-poster.png\" [[controls]]></video>"),
   "extra": ["movie", "cover", "play"],
   "explain": "video is the player, poster is the picture shown first, and controls shows the buttons."},
  {"type": "code", "title": "Spot the bug: the poster is missing",
   "html": "<p>The video should show the picture <code>ball-poster.png</code> before it plays, but it does not. Look closely at the name of the attribute and fix it.</p>",
   "starter": ["<video src=\"ball.mp4\" poser=\"ball-poster.png\" controls></video>"],
   "hint": "The attribute is spelled poster, with a t.",
   "checks": [has_attr("video", "poster", "ball-poster.png", "The video has the poster ball-poster.png", "The attribute must be spelled <code>poster</code> and hold <code>\"ball-poster.png\"</code>."), VALID],
   "solution": ["<video src=\"ball.mp4\" poster=\"ball-poster.png\" controls></video>"]},
  {"type": "code", "title": "Your turn: a video page",
   "html": "<p>Make a page with:</p><ul><li>A heading: <code>Watch the ball</code>.</li><li>A <strong>video</strong> that plays <code>ball.mp4</code>, with <strong>controls</strong> and the <strong>poster</strong> <code>ball-poster.png</code>.</li></ul>",
   "starter": ["<!-- Write your page here -->"],
   "hint": "Write <h1>Watch the ball</h1>, then <video src=\"ball.mp4\" poster=\"ball-poster.png\" controls></video>.",
   "checks": [cnt("h1", "There is a heading", "Add an <code>&lt;h1&gt;</code> heading.", min=1),
              has_attr("video", "src", "ball.mp4", "The video plays ball.mp4", "Add <code>src=\"ball.mp4\"</code> to the video tag."),
              present("video", "controls", "The video has controls", "Add the word <code>controls</code> inside the video tag."),
              has_attr("video", "poster", "ball-poster.png", "The video has the poster ball-poster.png", "Add <code>poster=\"ball-poster.png\"</code> to the video tag."), VALID],
   "solution": ["<h1>Watch the ball</h1>", "<video src=\"ball.mp4\" poster=\"ball-poster.png\" controls></video>"]},
 ]})

# ---------- Lesson 3: autoplay, muted, loop ----------
lessons.append({"id": "autoplay-muted-loop", "title": "autoplay, muted and loop",
 "summary": "Start a video by itself with autoplay and muted, and play it again and again with loop. Find out why browsers block autoplay with sound.",
 "steps": [
  {"type": "learn", "title": "Playing by itself",
   "html": "<p>The <strong>autoplay</strong> attribute starts a video as soon as the page opens, without a click. But browsers do not allow a video to start by itself <strong>with sound</strong>. Imagine every page blasting music the moment you open it. So browsers only autoplay a video that is silent.</p><!--term-->"
           "<p>The <strong>muted</strong> attribute turns the sound off. Write <code>autoplay</code> and <code>muted</code> together, and the video plays by itself with no sound. The visitor can still turn the sound on with the controls. Look at the picture.</p><!--term-->",
   "terms": [T["autoplay"], T["muted"]],
   "image": img("html2-media-autoplay", ALT["autoplay"]),
   "code": ["<h1>The ball</h1>", "<video src=\"ball.mp4\" autoplay muted controls></video>"],
   "after": "<ul><li>Try it. The ball starts bouncing by itself, and there is no sound.</li><li>Press the volume button in the player to hear the tock.</li><li>Delete the word <code>muted</code> and press Run. Most browsers will not start the video now. Add it back afterwards.</li></ul>",
   "cheat": [{"code": "<video src=\"ball.mp4\" autoplay muted></video>", "say": "Plays by itself, with no sound."}]},
  {"type": "quiz", "ask": "Why do browsers block a video that starts by itself with sound?",
   "options": ["A sound that starts by itself would annoy visitors", "Videos with sound are too big", "Sound does not work in browsers", "Only mp3 files can have sound"], "answer": 0,
   "explain": "Visitors do not want sound to start without warning. Browsers allow autoplay only when the video is muted."},
  {"type": "learn", "title": "Again and again",
   "html": "<p>When a video or a sound ends, it stops. The <strong>loop</strong> attribute makes it start again from the beginning, over and over. It works on <code>audio</code> and on <code>video</code>.</p><!--term-->"
           "<p>A short silent video that plays by itself and loops is often used as a moving picture on a page. You write all three words: <code>autoplay muted loop</code>.</p>",
   "terms": [T["loop"]],
   "code": ["<video src=\"ball.mp4\" autoplay muted loop controls></video>"],
   "after": "<ul><li>Try it. The ball bounces, and when it stops it starts again.</li><li>Delete the word <code>loop</code> and press Run. The video plays once and stops.</li><li>These words are attributes with no value. You can write them in any order.</li></ul>",
   "cheat": [{"code": "<video src=\"ball.mp4\" autoplay muted loop></video>", "say": "Plays by itself, silent, and repeats."}],
   "remember": REM[3]},
  {"type": "quiz", "predict": True, "ask": "Predict what happens. Choose your answer, then run it to check.",
   "code": ["<video src=\"ball.mp4\" autoplay muted loop></video>"],
   "options": ["The video starts by itself with no sound, and repeats", "The video waits for a click", "The video plays once with sound", "Nothing shows, because there are no controls"], "answer": 0,
   "explain": "autoplay starts it, muted keeps it silent so the browser allows it, and loop starts it again at the end. A video without controls still shows its picture."},
  {"type": "fill", "ask": "Complete the tag so the video starts by itself with no sound and plays again and again.",
   "code": L("<video src=\"ball.mp4\" [[autoplay]] [[muted]] [[loop]]></video>"),
   "extra": ["repeat", "silent", "start"],
   "explain": "autoplay starts the video, muted turns the sound off, and loop plays it again from the start."},
  {"type": "code", "title": "Spot the bug: the video will not start",
   "html": "<p>This video has <code>autoplay</code>, but it waits for a click. The browser blocks it because it has sound. Fix it so it starts by itself.</p>",
   "starter": ["<video src=\"ball.mp4\" autoplay controls></video>"],
   "hint": "Add the word muted to the video tag.",
   "checks": [present("video", "autoplay", "The video has autoplay", "Keep the word <code>autoplay</code> in the video tag."),
              present("video", "muted", "The video is muted", "Add the word <code>muted</code> to the video tag. Browsers only autoplay a video that has no sound."), VALID],
   "solution": ["<video src=\"ball.mp4\" autoplay muted controls></video>"]},
  {"type": "code", "title": "Your turn: a moving picture",
   "html": "<p>Make a page with a heading <code>Bouncing ball</code> and a <strong>video</strong> that plays <code>ball.mp4</code>. It must:</p><ul><li>start by itself (<strong>autoplay</strong>),</li><li>have no sound (<strong>muted</strong>),</li><li>start again when it ends (<strong>loop</strong>).</li></ul>",
   "starter": ["<!-- Write your page here -->"],
   "hint": "Write <video src=\"ball.mp4\" autoplay muted loop></video>.",
   "checks": [cnt("h1", "There is a heading", "Add an <code>&lt;h1&gt;</code> heading.", min=1),
              has_attr("video", "src", "ball.mp4", "The video plays ball.mp4", "Add <code>src=\"ball.mp4\"</code> to the video tag."),
              present("video", "autoplay", "The video has autoplay", "Add the word <code>autoplay</code> to the video tag."),
              present("video", "muted", "The video is muted", "Add the word <code>muted</code> to the video tag."),
              present("video", "loop", "The video has loop", "Add the word <code>loop</code> to the video tag."), VALID],
   "solution": ["<h1>Bouncing ball</h1>", "<video src=\"ball.mp4\" autoplay muted loop></video>"]},
 ]})

# ---------- Lesson 4: size and shape ----------
VID_CSS = ["video {", "  width: 100%;", "  max-width: 480px;", "  aspect-ratio: 16 / 9;", "}"]
lessons.append({"id": "video-size-shape", "title": "Video Size and Shape",
 "summary": "Set the width of a video in CSS, keep its shape with aspect-ratio, and avoid squashing it with a width and a height.",
 "steps": [
  {"type": "learn", "title": "Width and shape",
   "html": "<p>A video is a box, so you can size it with CSS, just like in Section 4. Use <code>width</code> and <code>max-width</code>. A width of <code>100%</code> with a <code>max-width</code> lets the video shrink on a phone and stop growing on a big screen.</p>"
           "<p>The <strong>shape</strong> of the box matters too. Its <strong>aspect ratio</strong> is the width compared with the height. Most videos are <strong>16 : 9</strong>, which is wide. Older ones are <strong>4 : 3</strong>, which is squarer. The <strong>aspect-ratio</strong> property tells the browser which shape to keep, so the height follows the width.</p><!--term-->"
           "<p>Set only the <strong>width</strong>, and let the height follow. If you set a width and a height by hand, you can squash or stretch the picture. Look at the picture.</p>",
   "terms": [T["aspect-ratio"]],
   "image": img("html2-media-ratio", ALT["ratio"]),
   "code": page(VID_CSS, ["<video src=\"ball.mp4\" poster=\"ball-poster.png\" controls></video>"], "Video size"),
   "after": "<ul><li>Try it. The video fills the line, but never gets wider than 480 pixels.</li><li>Change <code>480px</code> to <code>240px</code> and press Run. The video is smaller and keeps its shape.</li><li>Change <code>16 / 9</code> to <code>1 / 1</code> and press Run. The box is a square.</li></ul>",
   "cheat": [{"code": "video {\n  width: 100%;\n  max-width: 480px;\n  aspect-ratio: 16 / 9;\n}", "say": "A video that shrinks to fit and keeps its shape."}],
   "remember": REM[4]},
  {"type": "quiz", "ask": "What does <code>aspect-ratio: 16 / 9;</code> set?",
   "options": ["The shape of the box: wide, 16 parts across to 9 parts high", "The speed of the video", "The length of the video in seconds", "The size of the file"], "answer": 0,
   "explain": "The aspect ratio is the width compared with the height. 16 / 9 is the wide shape of most videos."},
  {"type": "quiz", "predict": True, "ask": "Predict how wide the video is on a big screen. Choose your answer, then run it to check.",
   "code": page(["video {", "  width: 100%;", "  max-width: 300px;", "}"], ["<video src=\"ball.mp4\" poster=\"ball-poster.png\" controls></video>"], "Predict"),
   "options": ["300 pixels wide", "As wide as the whole page", "100 pixels wide", "Zero pixels wide"], "answer": 0,
   "explain": "The width is 100% of the line, but max-width stops it at 300 pixels, so it is 300 pixels wide on a big screen."},
  {"type": "fill", "ask": "Complete the rule so the video fills the line, is never wider than 500 pixels, and stays wide.",
   "code": L("video {", "  [[width]]: 100%;", "  [[max-width]]: [[500px]];", "  [[aspect-ratio]]: 16 / 9;", "}"),
   "extra": ["height", "size", "ratio"],
   "explain": "width sets the size you want, max-width is the widest it may be, and aspect-ratio keeps the shape."},
  {"type": "code", "title": "Spot the bug: a squashed video",
   "html": "<p>The video is squashed flat because it has a width <strong>and</strong> a height. Take out the height so the shape follows the width.</p>",
   "starter": page(["video {", "  width: 400px;", "  height: 100px;", "}"], ["<video src=\"ball.mp4\" poster=\"ball-poster.png\" controls></video>"], "Video"),
   "hint": "Delete the height line.",
   "checks": [lacks("height\\s*:", "The video has no fixed height", "Delete the <code>height</code> line. Set the width only, and let the height follow."),
              rule("video", "width", label="The video has a width"), VALID],
   "solution": page(["video {", "  width: 400px;", "}"], ["<video src=\"ball.mp4\" poster=\"ball-poster.png\" controls></video>"], "Video")},
  {"type": "code", "title": "Your turn: a video that fits",
   "html": "<p>Write the CSS for the video. It must:</p><ul><li>be <strong>100%</strong> wide,</li><li>never be wider than <strong>480px</strong> (<code>max-width</code>),</li><li>keep the wide shape <strong>16 / 9</strong> (<code>aspect-ratio</code>).</li></ul>",
   "starter": page(["video {", "}"], ["<video src=\"ball.mp4\" poster=\"ball-poster.png\" controls></video>"], "Video"),
   "hint": "Write width: 100%; max-width: 480px; aspect-ratio: 16 / 9; inside the video rule.",
   "checks": [rule("video", "width", "100%"), rule("video", "max-width", "480px"),
              shows("video", "aspect-ratio", "16 / 9", "The video keeps the shape 16 / 9", "Add <code>aspect-ratio: 16 / 9;</code> to the video rule."),
              atmost("video", "width", 480, "The video is not wider than 480 pixels", "The video is too wide. Check the <code>max-width</code> rule."), VALID],
   "solution": page(VID_CSS, ["<video src=\"ball.mp4\" poster=\"ball-poster.png\" controls></video>"], "Video")},
 ]})

# ---------- Lesson 5: fallback and captions ----------
lessons.append({"id": "fallback-and-captions", "title": "Fallback Text and Captions",
 "summary": "Write words for browsers that cannot play a file, and add captions to a video with the track tag.",
 "steps": [
  {"type": "learn", "title": "Fallback text",
   "html": "<p>Some old browsers cannot play video or sound. What should they show? You can write words between the opening and closing tags. A browser that can play the file hides them. A browser that cannot play it shows them instead.</p><!--term-->"
           "<p>These words are called <strong>fallback text</strong>. Write something helpful, such as <code>Your browser cannot play this video.</code> Look at the picture.</p>",
   "terms": [T["Fallback text"]],
   "image": img("html2-media-fallback", ALT["fallback"]),
   "code": ["<video src=\"ball.mp4\" poster=\"ball-poster.png\" controls>", "  Your browser cannot play this video.", "</video>"],
   "after": "<ul><li>Try it. Your browser can play the video, so it hides the words.</li><li>The words sit between <code>&lt;video&gt;</code> and <code>&lt;/video&gt;</code>. You see them only when the video cannot play.</li><li>The same works for <code>audio</code>.</li></ul>",
   "cheat": [{"code": "<video src=\"ball.mp4\" controls>\n  Your browser cannot play this video.\n</video>", "say": "Fallback text sits between the video tags."}]},
  {"type": "quiz", "ask": "When does a browser show the words between the <code>video</code> tags?",
   "options": ["Only when it cannot play the video", "Always, above the video", "Only when the video is muted", "Only when the video ends"], "answer": 0,
   "explain": "A browser that can play the video hides the words. A browser that cannot play it shows them instead."},
  {"type": "learn", "title": "Captions",
   "html": "<p><strong>Captions</strong> are the words that people say or hear in a video, shown as text at the bottom of the picture. They help people who cannot hear, and anyone who watches with the sound off. They also help people who are learning the language.</p>"
           "<p>The <strong>track</strong> tag adds a captions file to a video. It goes inside the <code>video</code> tag. Write <code>kind=\"captions\"</code> and the file name in <code>src</code>. The captions file here is <code>ball.vtt</code>. You can also write <code>srclang=\"en\"</code> (the language) and <code>label=\"English\"</code> (the name in the menu).</p><!--term-->"
           "<p>The visitor turns captions on with the captions button in the player.</p>",
   "terms": [T["track"]],
   "code": ["<video src=\"ball.mp4\" poster=\"ball-poster.png\" controls>", "  <track kind=\"captions\" src=\"ball.vtt\" srclang=\"en\" label=\"English\">", "  Your browser cannot play this video.", "</video>"],
   "after": "<ul><li>Try it. Press play, then look for the captions button in the player and choose English. The words appear under the picture.</li><li>The track tag has no closing tag. It goes inside the video tag, before the fallback text.</li><li>The file <code>ball.vtt</code> holds each caption and the time when it appears.</li></ul>",
   "cheat": [{"code": "<track kind=\"captions\" src=\"ball.vtt\" srclang=\"en\" label=\"English\">", "say": "A captions file for a video."}],
   "remember": REM[5]},
  {"type": "quiz", "ask": "True or false? Captions help people who cannot hear the video.",
   "options": ["True", "False"], "answer": 0,
   "explain": "Captions show the spoken words and important sounds as text, so people who cannot hear can follow the video."},
  {"type": "fill", "ask": "Complete the tag that adds a captions file to the video.",
   "code": L("<video src=\"ball.mp4\" controls>", "  <[[track]] [[kind]]=\"[[captions]]\" src=\"ball.vtt\">", "</video>"),
   "extra": ["caption", "subtitle", "type"],
   "explain": "track adds a file of words. kind says what sort of words: captions. src names the file."},
  {"type": "code", "title": "Spot the bug: the track is in the wrong place",
   "html": "<p>The captions do not work. The <code>track</code> tag is outside the video tag. Move it <strong>inside</strong>, before the closing <code>&lt;/video&gt;</code>.</p>",
   "starter": ["<video src=\"ball.mp4\" controls></video>", "<track kind=\"captions\" src=\"ball.vtt\">"],
   "hint": "Cut the track line and paste it between the opening video tag and </video>.",
   "checks": [cnt("video track", "The track is inside the video tag", "Move the <code>track</code> tag so it sits between <code>&lt;video&gt;</code> and <code>&lt;/video&gt;</code>.", min=1), VALID],
   "solution": ["<video src=\"ball.mp4\" controls>", "  <track kind=\"captions\" src=\"ball.vtt\">", "</video>"]},
  {"type": "code", "title": "Your turn: a video for everyone",
   "html": "<p>Make a <strong>video</strong> that plays <code>ball.mp4</code> with <strong>controls</strong>. It needs:</p><ul><li>A <strong>track</strong> with <code>kind=\"captions\"</code> and the file <code>ball.vtt</code>.</li><li><strong>Fallback text</strong> after the track tag, for browsers that cannot play it.</li></ul>",
   "starter": ["<h1>Captions</h1>", "<!-- Write your video here -->"],
   "hint": "Write <video src=\"ball.mp4\" controls>, then the track tag, then your words, then </video>.",
   "checks": [has_attr("video", "src", "ball.mp4", "The video plays ball.mp4", "Add <code>src=\"ball.mp4\"</code> to the video tag."),
              present("video", "controls", "The video has controls", "Add the word <code>controls</code> to the video tag."),
              attr("video track", "kind", "captions", "The track has kind=\"captions\"", "Add <code>kind=\"captions\"</code> to the track tag."),
              has_attr("video track", "src", "ball.vtt", "The track uses ball.vtt", "Add <code>src=\"ball.vtt\"</code> to the track tag."),
              FALLBACK, VALID],
   "solution": ["<h1>Captions</h1>", "<video src=\"ball.mp4\" controls>", "  <track kind=\"captions\" src=\"ball.vtt\" srclang=\"en\" label=\"English\">", "  Your browser cannot play this video.", "</video>"]},
 ]})

# ---------- Lesson 6: iframe ----------
IF_CSS = ["iframe {", "  width: 100%;", "  height: 220px;", "  border: 2px solid navy;", "}"]
lessons.append({"id": "iframes", "title": "iframe: A Page Inside a Page",
 "summary": "Show another page inside a box on your page with iframe, describe it with title, and find out why some sites do not allow it.",
 "steps": [
  {"type": "learn", "title": "A window on another page",
   "html": "<p>An <strong>iframe</strong> shows a whole web page inside a box on your page. It is like a small window. The other page keeps its own scroll bar, and your own text carries on below. Look at the picture.</p><!--term-->"
           "<p>Write the address of the page in <code>src</code>. In this editor you can show <code>sample-page.html</code>, a small page we made for you. Set the size of the box with CSS, such as <code>width</code>, <code>height</code> and <code>border</code>.</p>",
   "terms": [T["iframe"]],
   "image": img("html2-media-iframe", ALT["iframe"]),
   "code": page(IF_CSS, ["<h1>A page inside a page</h1>", "<iframe src=\"sample-page.html\" title=\"A sample page\"></iframe>", "<p>My own text carries on here.</p>"], "iframe"),
   "after": "<ul><li>Try it. The sample page is shown in a box with a blue border. Scroll inside the box to see more of it.</li><li>Change <code>220px</code> to <code>100px</code> and press Run. The window is smaller, so you scroll more.</li><li>The words after the iframe are your own page.</li></ul>",
   "cheat": [{"code": "<iframe src=\"sample-page.html\" title=\"A sample page\"></iframe>", "say": "Shows another page in a box."}]},
  {"type": "quiz", "ask": "What does an iframe do?",
   "options": ["It shows another web page inside a box on your page", "It plays a sound", "It makes a picture bigger", "It adds captions to a video"], "answer": 0,
   "explain": "An iframe is a window onto another page. The src attribute says which page to show."},
  {"type": "learn", "title": "A title, and sites that say no",
   "html": "<p>Always give an iframe a <strong>title</strong>. A person who cannot see the page uses a screen reader, which reads the title out so they know what the box is. Make it a short description, such as <code>Map of the school</code>.</p><!--term-->"
           "<p>Be careful with other people's pages. Many websites tell browsers <strong>not</strong> to show their pages in an iframe, to keep their visitors safe. You then see an empty box or an error. Your own pages are always fine. Only put a page in an iframe if you trust it.</p>",
   "terms": [T["title"]],
   "code": page(IF_CSS, ["<iframe src=\"sample-page.html\" title=\"A sample page about the school\"></iframe>"], "Title"),
   "after": "<ul><li>Try it. The title does not show on the page. A screen reader reads it out.</li><li>Change the title to your own short description and press Run.</li><li>A box without a title is a mistake: a screen reader cannot say what it is.</li></ul>",
   "cheat": [{"code": "<iframe src=\"sample-page.html\" title=\"A sample page\"></iframe>", "say": "Always add a title."}],
   "remember": REM[6]},
  {"type": "quiz", "ask": "True or false? You can show any website in an iframe, and it always works.",
   "options": ["True", "False"], "answer": 1,
   "explain": "Many websites do not allow their pages to be shown in an iframe. You then see an empty box or an error. Your own pages work."},
  {"type": "fill", "ask": "Complete the tag so it shows sample-page.html and has a description for screen readers.",
   "code": L("<[[iframe]] [[src]]=\"sample-page.html\" [[title]]=\"A sample page\"></iframe>"),
   "extra": ["frame", "window", "href"],
   "explain": "iframe makes the box, src is the page to show, and title is a short description for screen readers."},
  {"type": "code", "title": "Spot the bug: no title",
   "html": "<p>This iframe has no title, so a screen reader cannot say what the box is. Add a short <code>title</code>.</p>",
   "starter": page(IF_CSS, ["<iframe src=\"sample-page.html\"></iframe>"], "iframe"),
   "hint": "Write title=\"A sample page\" inside the iframe tag.",
   "checks": [present("iframe", "title", "The iframe has a title", "Add a <code>title</code> to the iframe tag, such as <code>title=\"A sample page\"</code>."), VALID],
   "solution": page(IF_CSS, ["<iframe src=\"sample-page.html\" title=\"A sample page\"></iframe>"], "iframe")},
  {"type": "code", "title": "Your turn: a framed page",
   "html": "<p>Show the sample page in a box. The iframe needs:</p><ul><li><code>src=\"sample-page.html\"</code> and a <strong>title</strong>.</li><li>CSS: a <strong>width</strong> of 100%, a <strong>height</strong> of at least 150px and a <strong>border</strong>.</li></ul>",
   "starter": page(["iframe {", "}"], ["<h1>Framed</h1>", "<!-- Write your iframe here -->"], "Framed"),
   "hint": "Write <iframe src=\"sample-page.html\" title=\"...\"></iframe>, then in the rule: width: 100%; height: 200px; border: 2px solid navy;",
   "checks": [has_attr("iframe", "src", "sample-page.html", "The iframe shows sample-page.html", "Add <code>src=\"sample-page.html\"</code> to the iframe tag."),
              present("iframe", "title", "The iframe has a title", "Add a <code>title</code> to the iframe tag."),
              rule("iframe", "width", "100%"),
              atleast("iframe", "height", 150, "The box is at least 150 pixels tall", "Make the box taller: <code>height: 200px;</code> in the iframe rule."),
              atleast("iframe", "border-top-width", 1, "The box has a border", "Add a border, such as <code>border: 2px solid navy;</code>."), VALID],
   "solution": page(IF_CSS, ["<h1>Framed</h1>", "<iframe src=\"sample-page.html\" title=\"A sample page\"></iframe>"], "Framed")},
 ]})

# ---------- Lesson 7: Quiz and project ----------
STARTER7 = ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Music page</title>", "    <style>", "      /* Write your rules here */", "    </style>", "  </head>", "  <body>",
            "    <h1>My music page</h1>", "    <!-- Build your page here -->", "  </body>", "</html>"]
lessons.append({"id": "section-6-quiz-and-project", "title": "Section 6 Quiz and Project",
 "summary": "Check what you know about sound, video and iframes, then build a music page.",
 "steps": [
  {"type": "learn", "title": "Section 6 review",
   "html": "<p>Time to check what you have learned in Section 6.</p><ol><li>Answer six quiz questions.</li><li>Complete two pieces of code by filling in the gaps.</li><li>Build the section project: a music page.</li></ol><p>Look at the picture to remember how a video and its attributes fit together.</p>",
   "image": img("html2-media-video", ALT["video"]),
   "remember": REM[7]},
  {"type": "quiz", "ask": "Which attribute shows the play button and the volume on a player?",
   "options": ["controls", "buttons", "player", "show"], "answer": 0,
   "explain": "The controls attribute shows the buttons. Without it, an audio player is hidden."},
  {"type": "quiz", "ask": "True or false? A browser will start a video with sound by itself when you write <code>autoplay</code>.",
   "options": ["True", "False"], "answer": 1,
   "explain": "Browsers block autoplay when the video has sound. Add the muted attribute and it can start by itself."},
  {"type": "quiz", "ask": "What does <code>loop</code> do?",
   "options": ["It plays the sound or video again from the start when it ends", "It makes the video louder", "It shows the video in a circle", "It plays the video backwards"], "answer": 0,
   "explain": "loop starts the media again at the end, over and over."},
  {"type": "quiz", "predict": True, "ask": "Predict what the page shows. Choose your answer, then run it to check.",
   "code": ["<video src=\"ball.mp4\" poster=\"ball-poster.png\" muted loop></video>"],
   "options": ["The poster picture, and no buttons", "The video playing by itself", "The poster picture with buttons", "Nothing at all"], "answer": 0,
   "explain": "There is no autoplay, so the video does not start. There is no controls attribute, so there are no buttons. The poster is shown."},
  {"type": "quiz", "ask": "Which tag adds a captions file to a video?",
   "options": ["track", "caption", "subtitle", "text"], "answer": 0,
   "explain": "The track tag goes inside the video tag, with kind=\"captions\" and the file name in src. caption is a table tag."},
  {"type": "quiz", "ask": "Why should every iframe have a <code>title</code>?",
   "options": ["A screen reader reads it out to say what the box is", "It makes the page load faster", "It shows a heading above the box", "Without it the iframe is blocked"], "answer": 0,
   "explain": "People who cannot see the page use a screen reader, which reads out the title of the iframe."},
  {"type": "fill", "ask": "Complete the tag so the video starts by itself with no sound, and has buttons.",
   "code": L("<video src=\"ball.mp4\" [[autoplay]] [[muted]] [[controls]]></video>"),
   "extra": ["loop", "poster", "silent"],
   "explain": "autoplay starts it, muted keeps it silent so the browser allows it, and controls shows the buttons."},
  {"type": "fill", "ask": "Complete the CSS so the video fills the line, is never wider than 480 pixels, and stays wide.",
   "code": L("video {", "  [[width]]: [[100%]];", "  [[max-width]]: 480px;", "  [[aspect-ratio]]: 16 / 9;", "}"),
   "extra": ["height", "50%", "ratio"],
   "explain": "width and max-width set the size, and aspect-ratio keeps the wide shape."},
  {"type": "code", "title": "Project: music page", "project": True,
   "html": "<p>Build a <strong>music page</strong>. Write the page in the body and the CSS in the style block.</p>"
           "<ul><li>An <strong>audio</strong> player for <code>chime.mp3</code> with <strong>controls</strong>.</li><li>A <strong>video</strong> for <code>ball.mp4</code> with <strong>controls</strong>, the <strong>poster</strong> <code>ball-poster.png</code>, <strong>muted</strong> and <strong>loop</strong>.</li><li>Inside the video: a <strong>track</strong> with <code>kind=\"captions\"</code> and <code>ball.vtt</code>, and <strong>fallback text</strong> after it.</li><li>An <strong>iframe</strong> that shows <code>sample-page.html</code>, with a <strong>title</strong>.</li></ul>"
           "<p>Then style it:</p><ul><li>The video is <strong>100%</strong> wide, never wider than <strong>480px</strong>, with the shape <strong>16 / 9</strong>.</li><li>The iframe is <strong>100%</strong> wide, at least <strong>150px</strong> tall, with a border.</li></ul>",
   "starter": STARTER7,
   "hint": "Write <audio src=\"chime.mp3\" controls></audio>, then <video src=\"ball.mp4\" poster=\"ball-poster.png\" controls muted loop> with a <track kind=\"captions\" src=\"ball.vtt\"> and your words inside, then </video>, then <iframe src=\"sample-page.html\" title=\"...\"></iframe>. In the style block write video { width: 100%; max-width: 480px; aspect-ratio: 16 / 9; } and iframe { width: 100%; height: 200px; border: 2px solid navy; }",
   "checks": [NO_STYLE_ATTR,
              has_attr("audio", "src", "chime.mp3", "The audio plays chime.mp3", "Add an audio tag with <code>src=\"chime.mp3\"</code>."),
              present("audio", "controls", "The audio has controls", "Add the word <code>controls</code> to the audio tag."),
              has_attr("video", "src", "ball.mp4", "The video plays ball.mp4", "Add a video tag with <code>src=\"ball.mp4\"</code>."),
              present("video", "controls", "The video has controls", "Add the word <code>controls</code> to the video tag."),
              has_attr("video", "poster", "ball-poster.png", "The video has a poster", "Add <code>poster=\"ball-poster.png\"</code> to the video tag."),
              present("video", "muted", "The video is muted", "Add the word <code>muted</code> to the video tag."),
              present("video", "loop", "The video loops", "Add the word <code>loop</code> to the video tag."),
              attr("video track", "kind", "captions", "The video has a captions track", "Add <code>&lt;track kind=\"captions\" src=\"ball.vtt\"&gt;</code> inside the video tag."),
              FALLBACK,
              has_attr("iframe", "src", "sample-page.html", "The iframe shows sample-page.html", "Add an iframe with <code>src=\"sample-page.html\"</code>."),
              present("iframe", "title", "The iframe has a title", "Add a <code>title</code> to the iframe tag."),
              rule("video", "width", "100%"), rule("video", "max-width", "480px"),
              shows("video", "aspect-ratio", "16 / 9", "The video keeps the shape 16 / 9", "Add <code>aspect-ratio: 16 / 9;</code> to the video rule."),
              rule("iframe", "width", "100%"),
              atleast("iframe", "height", 150, "The iframe is at least 150 pixels tall", "Add <code>height: 200px;</code> to the iframe rule."),
              atleast("iframe", "border-top-width", 1, "The iframe has a border", "Add <code>border: 2px solid navy;</code> to the iframe rule."),
              VALID],
   "solution": ["<!DOCTYPE html>", "<html>", "  <head>", "    <title>Music page</title>", "    <style>", "      video {", "        width: 100%;", "        max-width: 480px;", "        aspect-ratio: 16 / 9;", "      }",
                "      iframe {", "        width: 100%;", "        height: 200px;", "        border: 2px solid navy;", "      }", "    </style>", "  </head>", "  <body>", "    <h1>My music page</h1>",
                "    <h2>A chime</h2>", "    <audio src=\"chime.mp3\" controls></audio>", "    <h2>The bouncing ball</h2>",
                "    <video src=\"ball.mp4\" poster=\"ball-poster.png\" controls muted loop>", "      <track kind=\"captions\" src=\"ball.vtt\" srclang=\"en\" label=\"English\">", "      Your browser cannot play this video.", "    </video>",
                "    <h2>A page inside a page</h2>", "    <iframe src=\"sample-page.html\" title=\"A sample page\"></iframe>", "  </body>", "</html>"]},
 ]})

for l in lessons:
    for s in l["steps"]:
        for c in s.get("checks", []):
            if c.get("text") == "":
                del c["text"]
    l.pop("certificate", None)

if __name__ == "__main__":
    json.dump({"lessons": lessons}, open(C2 / "section-6.json", "w"), indent=1, ensure_ascii=False)
    open(C2 / "section-6.json", "a").write("\n")
    print("lessons", len(lessons))
