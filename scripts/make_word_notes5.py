"""Builds content/word-course/notes-5.json (Word Basic, Section 5 notes). Run: python3 scripts/make_word_notes5.py
Each practice task has a starting page and a finished page; scripts/test_word_tasks.js compares them."""
import json

from make_word_section1 import WC, doc, img
from make_word_section5 import GALLERY, KEYS, NAV, READER, REM, T, UPDATE, styled


def terms(*words):
    return [{"term": w, "say": T[w]} for w in words]


def task(level, title, html, starter, solution, explain):
    return {"level": level, "title": title, "task": html, "starter": starter, "solution": doc(*solution), "explain": explain}


S, U, N = ["select", "style"], ["select", "font", "biu", "colour", "style", "update"], ["select", "style", "nav"]
big = lambda t, n=20: {"t": t, "look": f"b s:{n}"}
C = []
C.append({
    "id": "what-a-style-is", "lesson": "what-a-style-is", "title": "What a style is",
    "intro": "<p>A <strong>style</strong> is a set of formats with a name. One click gives a paragraph its size, its colour and its spacing.</p><p>Every paragraph has a style. If you never choose one, it is <strong>Normal</strong>.</p>",
    "terms": terms("Style", "Styles gallery"),
    "steps": ["Click anywhere in the paragraph. You do not have to select it.", "On the <strong>Home</strong> tab, find the <strong>Styles</strong> gallery.", "Click a style, such as <strong>Heading 1</strong>.", "To go back, click <strong>Normal</strong>."],
    "word": GALLERY, "images": [img("one-click-many-formats"), img("one-style-many-headings")],
    "example": {"title": "Two headings that match", "intro": "<p>Give both headings the same style.</p>",
                "doc": doc("Swimming", "The pool opens at seven.", "Climbing", "Ask for a helmet at the desk.", tools=S),
                "explain": ["Click in <strong>Swimming</strong> and click <strong>Heading 1</strong>.", "Do the same in <strong>Climbing</strong>.", "Click in the line below each heading. The button for <strong>Normal</strong> has the blue line."]},
    "mistakes": [{"wrong": "Making each heading by hand with size, colour and bold", "why": "It is slow, and the headings soon look different from each other.", "right": "Give them all the same style"},
                 {"wrong": "Selecting one word of a heading and clicking a style", "why": "Word may change only that word.", "right": "Click in the heading, with nothing selected"}],
    "practice": [
        task("Easy", "One heading", "<p>Give <strong>Lost cat</strong> the style <strong>Heading 1</strong>.</p>", doc("Lost cat", "She is grey and very friendly.", tools=S), [styled("Lost cat", "h1"), "She is grey and very friendly."],
             "<p>Click in Lost cat and click Heading 1.</p>"),
        task("Medium", "Clean up the headings", "<p>The two headings were made by hand. Give both the style <strong>Heading 1</strong>.</p>", doc({"t": "Monday", "look": "b s:18 c:red"}, "Soup and bread", {"t": "Tuesday", "look": "i s:14 c:blue"}, "Rice and beans", tools=S), [styled("Monday", "h1"), "Soup and bread", styled("Tuesday", "h1"), "Rice and beans"],
             "<p>Click in each heading and click Heading 1. The old formats go away, and the headings match.</p>")],
    "remember": REM[1]})
C.append({
    "id": "title-headings-and-normal", "lesson": "title-headings-and-normal", "title": "Title, headings and Normal",
    "intro": "<p>Each style has a job:</p><ul><li><strong>Title:</strong> the name of the whole document. Use it once.</li><li><strong>Heading 1:</strong> the name of a main part.</li><li><strong>Heading 2:</strong> the name of a smaller part inside a main part.</li><li><strong>Normal:</strong> ordinary text.</li></ul>",
    "terms": terms("Title", "Heading 1", "Heading 2", "Normal"),
    "steps": ["Give the first line the style <strong>Title</strong>.", "Find the main parts. Give each name the style <strong>Heading 1</strong>.", "Find the smaller parts. Give each name the style <strong>Heading 2</strong>.", "When you type, press <kbd>Enter</kbd> after a heading. Word goes back to Normal."],
    "word": KEYS, "images": [img("title-headings-and-normal"), img("enter-after-a-heading")],
    "example": {"title": "A page about a village", "intro": "<p>Choose a style for each line.</p>",
                "doc": doc("Our Village", "Places", "The mill", "It is now a museum.", "The bridge", "It is the oldest bridge on the river.", tools=S),
                "explain": ["<strong>Our Village</strong> is the name of the document: <strong>Title</strong>.", "<strong>Places</strong> is a main part: <strong>Heading 1</strong>.", "<strong>The mill</strong> and <strong>The bridge</strong> are parts of Places: <strong>Heading 2</strong>."]},
    "mistakes": [{"wrong": "Using Title for every heading", "why": "Readers cannot see which name is the most important.", "right": "Use Title once, then Heading 1 and Heading 2"},
                 {"wrong": "Giving a whole paragraph a heading style", "why": "If everything looks important, nothing stands out.", "right": "Keep headings short and use Normal for sentences"}],
    "practice": [
        task("Easy", "A title and a heading", "<p>Give <strong>Volcanoes</strong> the style Title and <strong>What is lava?</strong> the style Heading 1.</p>", doc("Volcanoes", "What is lava?", "Lava is hot, melted rock.", tools=S), [styled("Volcanoes", "t"), styled("What is lava?", "h1"), "Lava is hot, melted rock."],
             "<p>Click in the first line and click Title. Click in the second line and press Ctrl + Alt + 1.</p>"),
        task("Medium", "Parts inside a part", "<p><strong>Weather</strong> is a main part. <strong>Rain</strong> and <strong>Wind</strong> are smaller parts inside it. Choose the right styles.</p>", doc("Weather", "Rain", "Rain falls from clouds.", "Wind", "Wind is moving air.", tools=S), [styled("Weather", "h1"), styled("Rain", "h2"), "Rain falls from clouds.", styled("Wind", "h2"), "Wind is moving air."],
             "<p>Weather gets Heading 1. Rain and Wind get Heading 2.</p>")],
    "remember": REM[2]})
C.append({
    "id": "change-a-style", "lesson": "change-a-style", "title": "Change a style once",
    "intro": "<p>You can change how a style looks. Then all the text with that style changes, on every page.</p><p>Change one heading first. Then tell Word to use that look for the style.</p>",
    "terms": terms("Update to Match Selection"),
    "steps": ["Select one heading.", "Change its look, such as the colour or the size.", "On the <strong>Home</strong> tab, right-click the style of that heading.", "Click <strong>Update Heading 1 to Match Selection</strong>."],
    "word": UPDATE, "images": [img("update-to-match-selection"), img("by-hand-or-with-a-style")],
    "example": {"title": "Green headings", "intro": "<p>Make both headings green with one change to the style.</p>",
                "doc": doc(styled("Trees", "h1"), "An oak can live for hundreds of years.", styled("Flowers", "h1"), "Many flowers close at night.", tools=U),
                "explain": ["Double-click <strong>Trees</strong> and choose the font colour <strong>Green</strong>.", "Click the small arrow beside <strong>Heading 1</strong>.", "Click <strong>Update Heading 1 to Match Selection</strong>. Flowers turns green too."]},
    "mistakes": [{"wrong": "Changing thirty headings one by one", "why": "It takes a long time, and it is easy to forget one.", "right": "Change one and update the style"},
                 {"wrong": "Updating the wrong style", "why": "If you update Heading 2 while a Heading 1 is selected, the Heading 2 text takes the wrong look.", "right": "Check which style the selected text has. If it goes wrong, press Ctrl + Z"}],
    "practice": [
        task("Easy", "The style follows", "<p><strong>Tea</strong> already has the right look. Update <strong>Heading 1</strong> so that <strong>Coffee</strong> matches.</p>", doc(styled("Tea", "h1", "i s:24 c:purple"), "Use hot water.", styled("Coffee", "h1"), "Add milk if you like.", tools=U), [styled("Tea", "h1", "i s:24 c:purple"), "Use hot water.", styled("Coffee", "h1", "i s:24 c:purple"), "Add milk if you like."],
             "<p>Click in Tea. Click the small arrow beside Heading 1 and choose Update Heading 1 to Match Selection.</p>"),
        task("Medium", "Dark blue and bold", "<p>Make <strong>all</strong> the Heading 2 text <strong>bold</strong> and <strong>Dark Blue</strong>, by changing the style.</p>", doc(styled("Sports", "h1"), styled("Football", "h2"), "A team has eleven players.", styled("Basketball", "h2"), "A team has five players.", tools=U),
             [styled("Sports", "h1"), styled("Football", "h2", "b s:16 c:darkblue"), "A team has eleven players.", styled("Basketball", "h2", "b s:16 c:darkblue"), "A team has five players."],
             "<p>Select Football and make it bold and Dark Blue. Then update Heading 2 to match. The Heading 1 does not change.</p>")],
    "remember": REM[3]})
C.append({
    "id": "navigation-pane", "lesson": "navigation-pane", "title": "The Navigation pane",
    "intro": "<p>The <strong>Navigation pane</strong> shows a list of the headings in your document. Click one to go to that part.</p><p>It lists text with a heading style. The Title and ordinary text are not in the list.</p>",
    "terms": terms("Navigation pane"),
    "steps": ["Click <strong>View</strong> &gt; <strong>Navigation Pane</strong>, or press <kbd>Ctrl</kbd> + <kbd>F</kbd>.", "Click <strong>Headings</strong> at the top of the pane.", "Click a heading to go to that part.", "If a heading is missing, give it a heading style."],
    "word": NAV, "images": [img("navigation-pane"), img("what-shows-in-the-pane")],
    "example": {"title": "Find the missing heading", "intro": "<p>One heading on this page is not in the pane.</p>",
                "doc": doc(styled("Paint", "h1"), "Cover the floor with old newspaper.", big("Brushes"), "Wash them with warm water.", styled("Paper", "h1"), "Thick paper is best.", tools=N, navopen=True),
                "explain": ["Compare the page with the pane. <strong>Brushes</strong> is missing.", "Click in <strong>Brushes</strong> and click <strong>Heading 1</strong>.", "Now click <strong>Paper</strong> in the pane. The cursor goes there."]},
    "mistakes": [{"wrong": "Scrolling up and down to find a part", "why": "In a long document it takes a lot of time.", "right": "Open the Navigation pane and click the heading"},
                 {"wrong": "Making headings with bold and a big size", "why": "They do not show in the pane.", "right": "Use Heading 1 or Heading 2"}],
    "practice": [
        task("Easy", "Put it in the pane", "<p><strong>Rules</strong> is not in the pane. Give it the style <strong>Heading 1</strong>.</p>", doc(styled("Players", "h1"), "Two to four people can play.", big("Rules"), "The youngest player starts.", tools=N, navopen=True), [styled("Players", "h1"), "Two to four people can play.", styled("Rules", "h1"), "The youngest player starts."],
             "<p>Click in Rules and click Heading 1. It shows in the pane at once.</p>"),
        task("Medium", "Go there and change it", "<p>Use the pane to go to <strong>Price</strong>. Change <strong>5</strong> to <strong>6</strong>.</p>", doc(styled("Place", "h1"), "We meet in room 12.", "Please take off your shoes.", styled("Time", "h1"), "The class is on Tuesday at 17:00.", "It takes one hour.", styled("Price", "h1"), "Each class costs 5 euros.", tools=N),
             [styled("Place", "h1"), "We meet in room 12.", "Please take off your shoes.", styled("Time", "h1"), "The class is on Tuesday at 17:00.", "It takes one hour.", styled("Price", "h1"), "Each class costs 6 euros."],
             "<p>Open the pane and click Price. Click after the 5, press Backspace and type 6.</p>")],
    "remember": REM[4]})
C.append({
    "id": "headings-and-screen-readers", "lesson": "headings-and-screen-readers", "title": "Headings and screen readers",
    "intro": "<p>A <strong>screen reader</strong> reads a document aloud. With real headings, the listener can jump from part to part.</p><p>Headings have <strong>levels</strong>. A Heading 2 always belongs to the Heading 1 above it.</p>",
    "terms": terms("Screen reader", "Heading level"),
    "steps": ["Give every heading a heading style.", "Start with a <strong>Heading 1</strong>.", "Use <strong>Heading 2</strong> only for a part inside a Heading 1.", "Open the Navigation pane. Does the list make sense without the text?"],
    "word": READER, "images": [img("what-a-screen-reader-says"), img("heading-levels")],
    "example": {"title": "Read only the list", "intro": "<p>The pane shows what a listener finds when they jump through the headings.</p>",
                "doc": doc(styled("Before the match", "h1"), styled("Clothes", "h2"), "Bring your green shirt.", styled("After the match", "h2"), styled("Food", "h2"), "There is pasta for everyone.", tools=N, navopen=True),
                "explain": ["<strong>After the match</strong> is a main part, but it has the style Heading 2.", "In the pane it seems to belong to <strong>Before the match</strong>.", "Click in it and click <strong>Heading 1</strong>. Now the list makes sense."]},
    "mistakes": [{"wrong": "Choosing Heading 2 because you like its size", "why": "The level tells people how the document is built. The wrong level confuses them.", "right": "Choose the right level, then change how the style looks"},
                 {"wrong": "Starting a document with a Heading 2", "why": "The listener thinks that a part is missing.", "right": "Start with Heading 1"}],
    "practice": [
        task("Easy", "Start at the top level", "<p><strong>Plants</strong> is a main part. Give it the right style.</p>", doc(styled("Plants", "h2"), styled("Moss", "h2"), "Moss likes wet places.", styled("Animals", "h1"), "Frogs live near the pond.", tools=N, navopen=True), [styled("Plants", "h1"), styled("Moss", "h2"), "Moss likes wet places.", styled("Animals", "h1"), "Frogs live near the pond."],
             "<p>Click in Plants and click Heading 1. Moss is now a part of Plants.</p>"),
        task("Challenge", "Real headings for everyone", "<p>This page has no real headings. Use <strong>Title</strong> once, <strong>Heading 1</strong> for the two days, and <strong>Heading 2</strong> for <strong>Morning</strong> and <strong>Evening</strong>.</p>",
             doc(big("City Trip", 28), big("Saturday"), big("Morning", 16), "Boat trip on the canal.", big("Evening", 16), "Dinner near the station.", big("Sunday"), "The train home leaves at noon.", tools=N),
             [styled("City Trip", "t"), styled("Saturday", "h1"), styled("Morning", "h2"), "Boat trip on the canal.", styled("Evening", "h2"), "Dinner near the station.", styled("Sunday", "h1"), "The train home leaves at noon."],
             "<p>Title for City Trip. Heading 1 for Saturday and Sunday. Heading 2 for Morning and Evening, because they are parts of Saturday.</p>")],
    "remember": REM[5]})

(WC / "notes-5.json").write_text(json.dumps({
    "title": "Section 5 Notes: Styles",
    "summary": "Detailed notes for Word Basic Section 5: what a style is, Title, Heading 1, Heading 2 and Normal, changing a style once, the Navigation pane, and headings for people who use screen readers, with diagrams, pages to try and practice tasks.",
    "concepts": C}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote notes-5.json:", len(C), "concepts,", sum(len(c["practice"]) for c in C), "practice tasks")
