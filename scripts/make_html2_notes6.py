"""Builds content/html-course-2/notes-6.json (Section 6 notes; key word cards and alt text come from make_html2_section6.py).
Run: python3 scripts/make_html2_notes6.py"""
import json, sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from make_html2_section6 import T, ALT, C2, L, page   # noqa: E402


def terms(*names):
    return [{"term": T[n]["word"], "say": T[n]["say"]} for n in names]


def im(name):
    return {"src": f"html-course-2/{name}.svg", "alt": ALT[{"html2-media-audio": "audio", "html2-media-video": "video", "html2-media-autoplay": "autoplay", "html2-media-ratio": "ratio",
                                                           "html2-media-fallback": "fallback", "html2-media-iframe": "iframe"}[name]]}


def pts(*items):
    return '<ul class="pc-points">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


VIDEO = "<video src=\"ball.mp4\" poster=\"ball-poster.png\" controls></video>"

concepts = [
 {"id": "audio-and-video", "lesson": "sound-audio", "title": "Sound and video tags",
  "intro": "<p>The <strong>audio</strong> tag adds a sound player and the <strong>video</strong> tag adds a video player. Both take the name of the file in <code>src</code>. Add <strong>controls</strong> to show the play button, the bar and the volume. Without it, an audio player is hidden. A video can also have a <strong>poster</strong>, a picture that shows before the video starts. In these lessons you can use <code>chime.mp3</code>, <code>ball.mp4</code> and <code>ball-poster.png</code>.</p>",
  "terms": terms("audio", "controls", "video", "poster"),
  "steps": ["Choose the file. A sound is an mp3 and a video is an mp4. Both must be in the same folder as your page, or you write the path to them.",
            "Write <code>&lt;audio src=\"chime.mp3\" controls&gt;&lt;/audio&gt;</code> for a sound, or <code>&lt;video src=\"ball.mp4\" controls&gt;&lt;/video&gt;</code> for a video.",
            "Always write the closing tag.",
            "For a video, add <code>poster=\"ball-poster.png\"</code> to choose the first picture.",
            "Press Run, then press the play button to test the sound.",
            "Check that nothing starts by itself with a loud sound."],
  "images": [im("html2-media-audio"), im("html2-media-video")],
  "example": {"title": "a sound and a video", "intro": "<p>Click <strong>Try it</strong>. Press play on the sound and on the video. Then delete <code>controls</code> from the audio tag and press Run.</p>",
              "code": ["<h1>Sound and video</h1>", "<audio src=\"chime.mp3\" controls></audio>", VIDEO],
              "explain": ["The audio player has its buttons because of <code>controls</code>.", "The video shows its poster picture first.", "Without controls the audio player disappears."]},
  "mistakes": [
    {"wrong": "<audio src=\"chime.mp3\"></audio>", "why": "There is no controls attribute, so the player is hidden and the visitor cannot play the sound.", "right": "<audio src=\"chime.mp3\" controls></audio>"},
    {"wrong": "<video src=\"ball.mp4\" poser=\"ball-poster.png\" controls></video>", "why": "The attribute is spelled poster. A wrong name is ignored, so no poster shows.", "right": "<video src=\"ball.mp4\" poster=\"ball-poster.png\" controls></video>"},
    {"wrong": "<audio src=\"Chime.mp3\" controls></audio>", "why": "File names must match exactly, capital letters too. There is no file called Chime.mp3.", "right": "<audio src=\"chime.mp3\" controls></audio>"}],
  "practice": [
    {"level": "Easy", "title": "Show the player", "task": "<p>The sound player is hidden. Make it show its buttons.</p>",
     "starter": ["<audio src=\"chime.mp3\"></audio>"],
     "solution": ["<audio src=\"chime.mp3\" controls></audio>"],
     "explain": pts("<code>controls</code> shows the play button, the bar and the volume.")},
    {"level": "Medium", "title": "Add a cover picture", "task": "<p>Make the video show the picture <code>ball-poster.png</code> before it plays.</p>",
     "starter": ["<video src=\"ball.mp4\" controls></video>"],
     "solution": [VIDEO],
     "explain": pts("The poster attribute holds the name of a picture file.")},
    {"level": "Challenge", "title": "A sound and a video page", "task": "<p>Build a page with a heading <code>Media</code>, a sound player for <code>chime.mp3</code> and a video for <code>ball.mp4</code>. Both need controls.</p>",
     "starter": ["<!-- Write your page here -->"],
     "solution": ["<h1>Media</h1>", "<audio src=\"chime.mp3\" controls></audio>", "<video src=\"ball.mp4\" controls></video>"],
     "explain": pts("Each tag needs its own <code>controls</code>.", "Each tag needs its own closing tag.")}]},
 {"id": "autoplay-muted-loop", "lesson": "autoplay-muted-loop", "title": "autoplay, muted and loop",
  "intro": "<p>The <strong>autoplay</strong> attribute starts a video as soon as the page opens. Browsers block it when the video has sound, because a sound that starts by itself is annoying. So write <strong>muted</strong> as well, and the video plays by itself with no sound. The <strong>loop</strong> attribute plays a video or a sound again from the start when it ends. The visitor can still use the controls to turn the sound on.</p>",
  "terms": terms("autoplay", "muted", "loop"),
  "steps": ["Decide if the media really needs to start by itself. Most of the time it does not.",
            "If it does, write <code>autoplay</code> and <code>muted</code> together in the video tag.",
            "Add <code>loop</code> if it should repeat, such as a short moving picture.",
            "Keep <code>controls</code> so the visitor can pause it or turn the sound on.",
            "Press Run and check the video starts by itself.",
            "Remove <code>muted</code> to see that most browsers then wait for a click."],
  "images": [im("html2-media-autoplay")],
  "example": {"title": "a looping ball", "intro": "<p>Click <strong>Try it</strong>. Then delete <code>loop</code> and press Run, and watch what happens at the end.</p>",
              "code": ["<video src=\"ball.mp4\" autoplay muted loop controls></video>"],
              "explain": ["<code>autoplay muted</code> lets the video start by itself.", "<code>loop</code> starts it again when it ends.", "<code>controls</code> lets the visitor take charge."]},
  "mistakes": [
    {"wrong": "<video src=\"ball.mp4\" autoplay></video>", "why": "The video has sound, so the browser blocks autoplay and waits for a click.", "right": "<video src=\"ball.mp4\" autoplay muted></video>"},
    {"wrong": "<video src=\"ball.mp4\" loop=\"yes\" muted=\"on\"></video>", "why": "These attributes need no value. You only write the word.", "right": "<video src=\"ball.mp4\" loop muted></video>"},
    {"wrong": "<video src=\"ball.mp4\" autoplay muted></video>   <!-- no controls -->", "why": "A video that plays by itself and has no controls cannot be paused by the visitor.", "right": "<video src=\"ball.mp4\" autoplay muted controls></video>"}],
  "practice": [
    {"level": "Easy", "title": "Make it start", "task": "<p>This video waits for a click. Make it start by itself.</p>",
     "starter": ["<video src=\"ball.mp4\" autoplay controls></video>"],
     "solution": ["<video src=\"ball.mp4\" autoplay muted controls></video>"],
     "explain": pts("Autoplay only works when the video is muted.")},
    {"level": "Medium", "title": "Repeat the chime", "task": "<p>Make the sound play again when it ends.</p>",
     "starter": ["<audio src=\"chime.mp3\" controls></audio>"],
     "solution": ["<audio src=\"chime.mp3\" controls loop></audio>"],
     "explain": pts("<code>loop</code> works on audio too.")},
    {"level": "Challenge", "title": "A silent moving picture", "task": "<p>Make a video of <code>ball.mp4</code> that starts by itself, has no sound, and repeats.</p>",
     "starter": ["<!-- Write your video here -->"],
     "solution": ["<video src=\"ball.mp4\" autoplay muted loop></video>"],
     "explain": pts("Three attributes with no values: autoplay, muted and loop.")}]},
 {"id": "video-size-and-shape", "lesson": "video-size-shape", "title": "Video size and shape",
  "intro": "<p>A video is a box, so you set its size with CSS. Write <code>width: 100%;</code> with a <code>max-width</code>, so the video shrinks on a phone and stops growing on a big screen. The <strong>aspect-ratio</strong> property keeps the shape of the box: <code>16 / 9</code> is wide, like most videos, and <code>4 / 3</code> is squarer. Set the width and let the height follow. If you set a width and a height by hand, the picture can be squashed or stretched.</p>",
  "terms": terms("aspect-ratio"),
  "steps": ["Find the shape of your video. Most are 16 : 9.",
            "Write a rule for <code>video</code>.",
            "Set <code>width: 100%;</code> and a <code>max-width</code> in pixels.",
            "Add <code>aspect-ratio: 16 / 9;</code> to keep the shape.",
            "Do not set a height.",
            "Press Run, then press the Phone button above the preview to see the video on a small screen."],
  "images": [im("html2-media-ratio")],
  "example": {"title": "a video that fits", "intro": "<p>Click <strong>Try it</strong>. Press the Phone button above the preview, then the Desktop button.</p>",
              "code": page(["video {", "  width: 100%;", "  max-width: 400px;", "  aspect-ratio: 16 / 9;", "}"], [VIDEO], "Fit"),
              "explain": ["The video fills the line but never gets wider than 400 pixels.", "The height follows the width, so the shape stays wide.", "On a phone the video shrinks to fit."]},
  "mistakes": [
    {"wrong": "video { width: 400px; height: 100px; }", "why": "A width and a height set by hand give the box the wrong shape, so the picture can look squashed.", "right": "video { width: 400px; }"},
    {"wrong": "video { width: 900px; }", "why": "A fixed width is too wide for a phone, so the page scrolls sideways.", "right": "video { width: 100%; max-width: 900px; }"},
    {"wrong": "video { aspect-ratio: 16:9; }", "why": "CSS writes the ratio with a slash, with spaces around it.", "right": "video { aspect-ratio: 16 / 9; }"}],
  "practice": [
    {"level": "Easy", "title": "Half the line", "task": "<p>Make the video half as wide as the page.</p>",
     "starter": page(["video {", "}"], [VIDEO], "Half"),
     "solution": page(["video {", "  width: 50%;", "}"], [VIDEO], "Half"),
     "explain": pts("A percentage is a share of the space around the video.")},
    {"level": "Medium", "title": "A square box", "task": "<p>Give the video box a square shape, and a width of 300 pixels.</p>",
     "starter": page(["video {", "}"], [VIDEO], "Square"),
     "solution": page(["video {", "  width: 300px;", "  aspect-ratio: 1 / 1;", "}"], [VIDEO], "Square"),
     "explain": pts("1 / 1 means the width and the height are the same.")},
    {"level": "Challenge", "title": "Fit a phone", "task": "<p>Make the video fill the line, never be wider than 450 pixels, and keep a wide 16 / 9 shape.</p>",
     "starter": page(["video {", "}"], [VIDEO], "Fit"),
     "solution": page(["video {", "  width: 100%;", "  max-width: 450px;", "  aspect-ratio: 16 / 9;", "}"], [VIDEO], "Fit"),
     "explain": pts("max-width stops it growing.", "aspect-ratio keeps the shape.")}]},
 {"id": "fallback-and-captions", "lesson": "fallback-and-captions", "title": "Fallback text and captions",
  "intro": "<p>Words written between the opening and closing <code>video</code> or <code>audio</code> tags are <strong>fallback text</strong>. A browser that can play the file hides them, and a browser that cannot shows them instead. <strong>Captions</strong> are the words that people say or hear, shown as text. The <strong>track</strong> tag adds a captions file to a video. It goes inside the video tag, with <code>kind=\"captions\"</code> and the file name in <code>src</code>. Captions help people who cannot hear, and anyone watching with the sound off.</p>",
  "terms": terms("Fallback text", "track"),
  "steps": ["Write the video tag with <code>src</code> and <code>controls</code>.",
            "Inside it, write <code>&lt;track kind=\"captions\" src=\"ball.vtt\"&gt;</code>.",
            "Add <code>srclang=\"en\"</code> and <code>label=\"English\"</code> so the player can name the captions.",
            "After the track tag, write the fallback text.",
            "Close the video tag with <code>&lt;/video&gt;</code>.",
            "Press Run, press play and choose the captions in the player."],
  "images": [im("html2-media-fallback")],
  "example": {"title": "a video with captions", "intro": "<p>Click <strong>Try it</strong>. Press play and turn on the captions in the player.</p>",
              "code": ["<video src=\"ball.mp4\" poster=\"ball-poster.png\" controls>", "  <track kind=\"captions\" src=\"ball.vtt\" srclang=\"en\" label=\"English\">", "  Your browser cannot play this video.", "</video>"],
              "explain": ["The track tag holds the captions file.", "The words under it are the fallback text.", "The track tag has no closing tag."]},
  "mistakes": [
    {"wrong": "<video src=\"ball.mp4\" controls></video>\n<track kind=\"captions\" src=\"ball.vtt\">", "why": "The track tag is outside the video tag, so the captions belong to nothing.", "right": "<video src=\"ball.mp4\" controls>\n  <track kind=\"captions\" src=\"ball.vtt\">\n</video>"},
    {"wrong": "<track kind=\"captions\" src=\"ball.vtt\"></track>", "why": "A track tag has no closing tag.", "right": "<track kind=\"captions\" src=\"ball.vtt\">"},
    {"wrong": "<video src=\"ball.mp4\" controls>Sorry</video>", "why": "Fallback text should say what is missing and why, not just one word.", "right": "<video src=\"ball.mp4\" controls>Your browser cannot play this video.</video>"}],
  "practice": [
    {"level": "Easy", "title": "Add fallback text", "task": "<p>Write the words <code>Your browser cannot play this sound.</code> between the audio tags.</p>",
     "starter": ["<audio src=\"chime.mp3\" controls></audio>"],
     "solution": ["<audio src=\"chime.mp3\" controls>Your browser cannot play this sound.</audio>"],
     "explain": pts("The words sit between the opening and closing tags.")},
    {"level": "Medium", "title": "Add captions", "task": "<p>Add a captions track that uses <code>ball.vtt</code>.</p>",
     "starter": ["<video src=\"ball.mp4\" controls>", "</video>"],
     "solution": ["<video src=\"ball.mp4\" controls>", "  <track kind=\"captions\" src=\"ball.vtt\">", "</video>"],
     "explain": pts("track goes inside the video tag.", "kind says what sort of words it holds.")},
    {"level": "Challenge", "title": "A video for everyone", "task": "<p>Make the track say its language is English and give it the label <code>English</code>. Then add fallback text after it.</p>",
     "starter": ["<video src=\"ball.mp4\" controls>", "  <track kind=\"captions\" src=\"ball.vtt\">", "</video>"],
     "solution": ["<video src=\"ball.mp4\" controls>", "  <track kind=\"captions\" src=\"ball.vtt\" srclang=\"en\" label=\"English\">", "  Your browser cannot play this video.", "</video>"],
     "explain": pts("srclang is the language code, and label is the name in the menu.")}]},
 {"id": "iframes", "lesson": "iframes", "title": "iframes",
  "intro": "<p>An <strong>iframe</strong> shows another web page inside a box on your page. The <code>src</code> attribute says which page to show. Set the size of the box with CSS. Always give it a <strong>title</strong>, a short description that a screen reader reads out. Many websites do not allow their pages to be shown in an iframe, and then you see an empty box. Your own pages always work. Only show pages that you trust.</p>",
  "terms": terms("iframe", "title"),
  "steps": ["Decide which page to show. In this editor you can use <code>sample-page.html</code>.",
            "Write <code>&lt;iframe src=\"sample-page.html\" title=\"A sample page\"&gt;&lt;/iframe&gt;</code>.",
            "Write a rule for <code>iframe</code> with a <code>width</code>, a <code>height</code> and a <code>border</code>.",
            "Make the title a short description of what is inside.",
            "Press Run and scroll inside the box.",
            "Check that your own text carries on below the box."],
  "images": [im("html2-media-iframe")],
  "example": {"title": "a framed page", "intro": "<p>Click <strong>Try it</strong>. Scroll inside the box. Then change the height and press Run.</p>",
              "code": page(["iframe {", "  width: 100%;", "  height: 200px;", "  border: 2px solid navy;", "}"], ["<h1>A framed page</h1>", "<iframe src=\"sample-page.html\" title=\"A sample page\"></iframe>", "<p>This text is on my own page.</p>"], "Frame"),
              "explain": ["The box shows a whole page, with its own scroll bar.", "The title is for screen readers and does not show.", "The paragraph after the box is on your own page."]},
  "mistakes": [
    {"wrong": "<iframe src=\"sample-page.html\"></iframe>", "why": "There is no title, so a screen reader cannot say what the box is.", "right": "<iframe src=\"sample-page.html\" title=\"A sample page\"></iframe>"},
    {"wrong": "<iframe src=\"sample-page.html\" />", "why": "An iframe needs a closing tag. Without it, the rest of the page can disappear.", "right": "<iframe src=\"sample-page.html\" title=\"A sample page\"></iframe>"},
    {"wrong": "<iframe src=\"https://www.some-big-site.com\" title=\"Big site\"></iframe>", "why": "Many big sites do not allow an iframe, so the box stays empty. Test it before you rely on it.", "right": "<iframe src=\"sample-page.html\" title=\"A sample page\"></iframe>"}],
  "practice": [
    {"level": "Easy", "title": "Show the sample page", "task": "<p>Show <code>sample-page.html</code> in an iframe with a title.</p>",
     "starter": ["<h1>Framed</h1>"],
     "solution": ["<h1>Framed</h1>", "<iframe src=\"sample-page.html\" title=\"A sample page\"></iframe>"],
     "explain": pts("src is the page to show.", "title describes it for screen readers.")},
    {"level": "Medium", "title": "Size the box", "task": "<p>Make the iframe as wide as the page and 250 pixels tall.</p>",
     "starter": page(["iframe {", "}"], ["<iframe src=\"sample-page.html\" title=\"A sample page\"></iframe>"], "Size"),
     "solution": page(["iframe {", "  width: 100%;", "  height: 250px;", "}"], ["<iframe src=\"sample-page.html\" title=\"A sample page\"></iframe>"], "Size"),
     "explain": pts("The box is sized with CSS, like any other box.")},
    {"level": "Challenge", "title": "A box with a frame", "task": "<p>Give the iframe a 3 pixel solid green border, and 12 pixels of space under it with a margin.</p>",
     "starter": page(["iframe {", "  width: 100%;", "  height: 200px;", "}"], ["<iframe src=\"sample-page.html\" title=\"A sample page\"></iframe>", "<p>My text.</p>"], "Border"),
     "solution": page(["iframe {", "  width: 100%;", "  height: 200px;", "  border: 3px solid green;", "  margin-bottom: 12px;", "}"], ["<iframe src=\"sample-page.html\" title=\"A sample page\"></iframe>", "<p>My text.</p>"], "Border"),
     "explain": pts("An iframe is a box, so the box model from Section 4 works on it.")}]},
]
notes = {"title": "Section 6 Notes: Sound, Video and Embeds",
         "summary": "Detailed notes for Section 6 of HTML and CSS Advanced: the audio and video tags with controls and poster, autoplay, muted and loop, video size and aspect-ratio, fallback text and captions with the track tag, and showing another page with iframe, with diagrams, worked examples, common mistakes and practice tasks.",
         "concepts": concepts}
json.dump(notes, open(C2 / "notes-6.json", "w"), indent=1, ensure_ascii=False)
open(C2 / "notes-6.json", "a").write("\n")
print("concepts", len(concepts))
