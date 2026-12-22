"""Builds content/word-course/notes-2.json (Word Basic, Section 2 notes). Run: python3 scripts/make_word_notes2.py
Each practice task has a starting page and a finished page; scripts/test_word_tasks.js compares them."""
import json

from make_word_section1 import WC, doc, img
from make_word_section2 import CLIP, FIND, MARKS, REM, SELECT, SPELL, T, TEXT


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, solution, explain):
    return {"level": level, "title": title, "task": html, "starter": starter, "solution": doc(*solution), "explain": explain}


SEL, CUT, PASTE, FND = ["select"], ["select", "clip"], ["select", "clip", "text"], ["select", "find"]
C = []
C.append({
    "id": "selecting-text", "lesson": "selecting-text", "title": "Selecting text",
    "intro": "<p>Selecting tells Word which text you want to change. Selected text has a coloured background. The next thing you do, such as typing or pressing <kbd>Delete</kbd>, changes only that text.</p>",
    "terms": terms("Select"),
    "steps": ["For one word, double-click it.", "For one line, click in the space to the left of it.", "For one paragraph, click three times in it.", "For any other part, hold the mouse button down and drag.", "For everything, press <kbd>Ctrl</kbd> + <kbd>A</kbd>.", "To stop selecting, click once anywhere on the page."],
    "word": SELECT, "images": [img("ways-to-select")],
    "example": {"title": "Replace a word in one go", "intro": "<p>Change <strong>small</strong> to <strong>huge</strong> without pressing Backspace.</p>",
                "doc": doc("A small dog ran across the field.", tools=SEL),
                "explain": ["Double-click the word small. The status bar shows that 1 word is selected.", "Type <strong>huge</strong>. It takes the place of the selected word."]},
    "mistakes": [{"wrong": "Pressing a letter while the whole page is selected", "why": "That letter replaces everything on the page.", "right": "Press Ctrl + Z straight away to get the page back"},
                 {"wrong": "Pressing Backspace 30 times to remove a sentence", "why": "It is slow, and it is easy to go too far.", "right": "Select the sentence, then press Delete once"}],
    "practice": [
        task("Easy", "One word less", "<p>Select the word <strong>very</strong> and delete it.</p>", doc("It was a very windy day.", tools=SEL), ["It was a windy day."],
             "<p>Double-click very and press Delete. If two spaces are left together, remove one of them.</p>"),
        task("Medium", "Remove a paragraph", "<p>The shop has sold all its hats. Remove the paragraph about hats.</p>", doc("We have new gloves in four colours.", "Our hats are half price this week.", "Come and see us on Station Road.", tools=SEL), ["We have new gloves in four colours.", "Come and see us on Station Road."],
             "<p>Click three times in the paragraph about hats and press Delete. The paragraph mark goes too, so no empty line is left.</p>")],
    "remember": REM[1]})
C.append({
    "id": "cut-copy-and-paste", "lesson": "cut-copy-and-paste", "title": "Cut, copy and paste",
    "intro": "<p>Cut and Copy both put the selected text on the clipboard. The difference is what happens on the page: <strong>Cut</strong> takes the text away and <strong>Copy</strong> leaves it there.</p><p><strong>Paste</strong> puts the text at the cursor. You can paste the same text as many times as you like.</p>",
    "terms": terms("Cut", "Copy", "Paste", "Clipboard"),
    "steps": ["Select the text.", "Press <kbd>Ctrl</kbd> + <kbd>X</kbd> to move it, or <kbd>Ctrl</kbd> + <kbd>C</kbd> to repeat it.", "Click where the text should go.", "Press <kbd>Ctrl</kbd> + <kbd>V</kbd>."],
    "word": CLIP, "images": [img("cut-or-copy"), img("the-clipboard")],
    "example": {"title": "Move a line to the top", "intro": "<p>The title is at the bottom of this page. Move it to the top.</p>",
                "doc": doc("Two eggs", "One cup of milk", "Things to buy", tools=CUT),
                "explain": ["Click three times in <strong>Things to buy</strong> and click <strong>Cut</strong>.", "Click just before the T in Two.", "Click <strong>Paste</strong>. The title is now the first line."]},
    "mistakes": [{"wrong": "Cutting two things, one after the other, before you paste", "why": "The second cut takes the place of the first one, so Paste gives you only the last thing.", "right": "Cut and paste the first thing, then cut and paste the second"},
                 {"wrong": "Pasting without looking at the cursor", "why": "The text can land in the middle of a word.", "right": "Click in the right place first, then paste"}],
    "practice": [
        task("Easy", "Move a word", "<p>Move the word <strong>slowly</strong> to the end of the sentence, before the full stop.</p>", doc("The tortoise slowly walked home.", tools=CUT), ["The tortoise walked home slowly."],
             "<p>Double-click slowly and cut it. Click just before the full stop and paste. Check there is one space before the word.</p>"),
        task("Medium", "Copy the address", "<p>Copy the address and paste it as a new line at the end.</p>", doc("5 Hill Road", "Please send the books to:", tools=CUT), ["5 Hill Road", "Please send the books to:", "5 Hill Road"],
             "<p>Use Copy, not Cut. Click at the end of the last line, press Enter, then paste.</p>"),
        task("Challenge", "Put the day in order", "<p>Put these lines in the order they happen, from morning to night.</p>", doc("I eat lunch with my friends.", "I go to bed at nine.", "I wake up at seven.", tools=CUT), ["I wake up at seven.", "I eat lunch with my friends.", "I go to bed at nine."],
             "<p>Cut the line about waking up and paste it before the line about lunch. One move is enough.</p>")],
    "remember": REM[2]})
C.append({
    "id": "paste-text-only", "lesson": "paste-text-only", "title": "Paste text only",
    "intro": "<p>Text from a website or another document has its own formatting. A normal paste often brings it along, and then your page has many different looks.</p><p>With <strong>Keep Text Only</strong> you get the words and nothing else.</p>",
    "terms": terms("Formatting", "Keep Text Only"),
    "steps": ["Copy the text from the website.", "Click where it should go in your document.", "Press <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>V</kbd>.", "Write down where the words came from."],
    "word": TEXT, "images": [img("paste-or-text-only")],
    "example": {"title": "Try both ways", "intro": "<p>Copy the text from the web page. Paste it the normal way and look at it. Click <strong>Undo</strong>, then use <strong>Keep Text Only</strong>.</p>",
                "doc": doc("My notes about spiders", "", tools=PASTE, web={"title": "Web page: Spider facts", "t": "Spiders have eight legs."}),
                "explain": ["The normal paste keeps the blue text and the yellow background.", "Keep Text Only gives the new line the same look as your heading.", "The words are the same both times."]},
    "mistakes": [{"wrong": "A report with five different fonts", "why": "Each piece kept the look of the website it came from.", "right": "Paste every piece with Keep Text Only"},
                 {"wrong": "Copying a whole page and handing it in", "why": "Those are not your words, even if they look the same as yours.", "right": "Write it in your own words and say where the facts came from"}],
    "practice": [
        task("Easy", "A matching line", "<p>Add the text from the web page as the second line, so it matches the heading.</p>", doc("Facts about snails", "", tools=PASTE, web={"title": "Web page: Garden animals", "t": "Snails move very slowly."}), ["Facts about snails", "Snails move very slowly."],
             "<p>Click Copy this text. Click on the empty second line and click Keep Text Only.</p>"),
        task("Medium", "Finish the sentence", "<p>Use the text from the web page to finish the sentence. The whole sentence should have the same look.</p>", doc("The guide says that ", tools=PASTE, web={"title": "Web page: City guide", "t": "the old bridge is open all year."}), ["The guide says that the old bridge is open all year."],
             "<p>Click at the end of the line, after the space, and use Keep Text Only.</p>")],
    "remember": REM[3]})
C.append({
    "id": "show-hide-marks", "lesson": "show-hide-marks", "title": "Show/Hide marks",
    "intro": "<p>The <strong>\u00b6</strong> button shows what the space bar, <kbd>Tab</kbd> and <kbd>Enter</kbd> left on the page. Use it when a gap looks strange.</p><ul><li>A <strong>dot</strong> in the middle of the line is a space.</li><li>A <strong>\u00b6</strong> is the end of a paragraph.</li><li>An <strong>arrow</strong> is a tab.</li></ul>",
    "terms": terms("Show/Hide (\u00b6)", "Paragraph mark (\u00b6)"),
    "steps": ["Click <strong>\u00b6</strong> to show the marks.", "Look for two or more dots together. Leave only one between words.", "Look for a \u00b6 on a line by itself. Click there and press <kbd>Backspace</kbd>.", "Click <strong>\u00b6</strong> again to hide the marks."],
    "word": MARKS, "images": [img("marks-on-a-page")],
    "example": {"title": "Find three hidden problems", "intro": "<p>The marks are showing. This page has two places with extra spaces and one empty line. Can you find them?</p>",
                "doc": doc("Swimming  lessons", "", "Lessons start   on Monday.", marks=True, tools=SEL),
                "explain": ["There are two dots in <strong>Swimming lessons</strong>.", "The second line has only a \u00b6, so it is empty.", "There are three dots before <strong>on</strong>."]},
    "mistakes": [{"wrong": "Pushing a heading to the middle with the space bar", "why": "It moves out of place when the words or the font change.", "right": "Use the Center button, which you will meet in Section 4"},
                 {"wrong": "Thinking the marks will be on the printed page", "why": "They show only on the screen.", "right": "Leave them on while you work if they help you"}],
    "practice": [
        task("Easy", "One space each", "<p>Leave only one space between the words.</p>", doc("Our  cat   likes  fish.", marks=True, tools=SEL), ["Our cat likes fish."],
             "<p>Click after the extra dots and press Backspace until one dot is left in each place.</p>"),
        task("Medium", "No empty lines", "<p>Remove the empty lines and the spaces in front of the heading.</p>", doc("     Book sale", "", "All books cost one coin.", "", "Open until noon.", tools=SEL), ["Book sale", "All books cost one coin.", "Open until noon."],
             "<p>Show the marks. Remove the dots before Book sale, then click on each empty line and press Backspace.</p>")],
    "remember": REM[4]})
C.append({
    "id": "find-and-replace", "lesson": "find-and-replace", "title": "Find and Replace",
    "intro": "<p>Use Find and Replace when the same word must change in many places, such as a name, a day or a word you always spell wrong.</p><p>Word matches letters, not meaning. Two boxes help you find only the words you want.</p>",
    "terms": terms("Find and Replace", "Replace All", "Match case", "Find whole words only"),
    "steps": ["Press <kbd>Ctrl</kbd> + <kbd>H</kbd>.", "Type the old word in <strong>Find what</strong>.", "Type the new word in <strong>Replace with</strong>.", "If you need them, click <strong>More</strong> and tick <strong>Match case</strong> or <strong>Find whole words only</strong>.", "Click <strong>Find Next</strong> to look at a match and <strong>Replace</strong> to change it, or click <strong>Replace All</strong>.", "Read the page again. If it went wrong, press <kbd>Ctrl</kbd> + <kbd>Z</kbd>."],
    "word": FIND, "images": [img("find-and-replace"), img("whole-words-and-match-case")],
    "example": {"title": "Change he, but not the", "intro": "<p>Open <strong>Replace</strong>, type <strong>he</strong> and look at the number of matches. Then tick <strong>Find whole words only</strong>.</p>",
                "doc": doc("Then he went to the kitchen, where he made tea.", tools=FND),
                "explain": ["Without the box ticked there are 6 matches, because he is also inside Then, the, kitchen and where.", "With the box ticked there are only 2.", "Now you can change he to <strong>she</strong> safely."]},
    "mistakes": [{"wrong": "Using Replace All without looking first", "why": "Short words are often inside longer words, so party can turn into pmusicy.", "right": "Click Find Next a few times first, or tick Find whole words only"}],
    "practice": [
        task("Easy", "A new name", "<p>Change <strong>Rex</strong> to <strong>Milo</strong> everywhere.</p>", doc("Rex is two years old.", "Every day Rex and I run in the park.", "Rex sleeps on my bed.", tools=FND), ["Milo is two years old.", "Every day Milo and I run in the park.", "Milo sleeps on my bed."],
             "<p>Open Replace, type Rex and Milo, then click Replace All. It makes 3 changes.</p>"),
        task("Medium", "Only the whole word", "<p>Change <strong>car</strong> to <strong>van</strong>, but leave the other words alone.</p>", doc("The car was full of carrots.", "Take care when you park the car.", tools=FND), ["The van was full of carrots.", "Take care when you park the van."],
             "<p>Tick Find whole words only, so carrots and care do not change.</p>"),
        task("Challenge", "One, but not the other", "<p>Change <strong>ten</strong> to <strong>nine</strong> in the first line only.</p>", doc("The shop opens at ten.", "It has ten kinds of cheese.", tools=FND), ["The shop opens at nine.", "It has ten kinds of cheese."],
             "<p>Do not use Replace All here. Click Find Next to go to the first match, click Replace once, then click Close.</p>")],
    "remember": REM[5]})
C.append({
    "id": "spelling-and-grammar", "lesson": "spelling-and-grammar", "title": "Spelling and grammar",
    "intro": "<p>Word puts a red wavy line under a word that is not in its dictionary, and a blue double line where the grammar may be wrong.</p><p>The lines are a help, not a promise. Some mistakes have no line, and some lines are under words that are right, such as names.</p>",
    "terms": terms("Spelling mark"),
    "steps": ["Look for lines under your words.", "Right-click the word and choose the right spelling.", "If the word is right, such as a name, choose <strong>Ignore</strong>.", "Then read your work slowly from start to end. Look for real words in the wrong place."],
    "word": SPELL, "images": [img("spelling-marks"), img("what-the-checker-misses")],
    "example": {"title": "One marked, one missed", "intro": "<p>Fix the marked word. Then find the mistake with no line.</p>",
                "doc": doc("My freind gave me a book. I will read it tonite.", "It is about a night who fights a dragon.", tools=SEL, spell={"freind": ["friend"], "tonite": ["tonight"]}),
                "explain": ["<strong>freind</strong> and <strong>tonite</strong> are marked, so they are easy to find.", "<strong>night</strong> should be <strong>knight</strong>. Night is a real word, so it has no line here."]},
    "mistakes": [{"wrong": "No red lines, so the letter is perfect", "why": "The checker can miss words such as form, to and their when they are in the wrong place.", "right": "Read the letter yourself, or ask a friend to read it"},
                 {"wrong": "Clicking the first suggestion every time", "why": "Word guesses, and the first guess can be the wrong word.", "right": "Read all the suggestions before you choose"}],
    "practice": [
        task("Easy", "Two red lines", "<p>Fix the two marked words.</p>", doc("The libary is closed tommorow.", tools=SEL, spell={"libary": ["library"], "tommorow": ["tomorrow", "tomorrows"]}), ["The library is closed tomorrow."],
             "<p>Click Check spelling, or right-click each word, and choose the right spelling.</p>"),
        task("Medium", "No lines to help you", "<p>Each line has one real word in the wrong place. Fix them.</p>", doc("I have too cats and a dog.", "Can you here the rain?", tools=SEL, spell={"raine": ["rain"]}), ["I have two cats and a dog.", "Can you hear the rain?"],
             "<p>Too means also or very, so the number needs <strong>two</strong>. You listen with your ears, and <strong>hear</strong> has the word ear in it.</p>")],
    "remember": REM[6]})

(WC / "notes-2.json").write_text(json.dumps({
    "title": "Section 2 Notes: Selecting and Editing",
    "summary": "Detailed notes for Word Basic Section 2: selecting text, cut, copy and paste, Keep Text Only, Show/Hide marks, Find and Replace, and checking spelling and grammar, with diagrams, pages to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-2.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
