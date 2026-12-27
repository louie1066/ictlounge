"""Windows 11 course, Section 8: Make Windows Fit You. See win_course_lib.py."""
from win_course_lib import *

PICTURES = {
    "taskbar-places.svg": "Four small screens in a 2x2 grid, each with a taskbar on a different edge. Labels: 'Bottom', 'Top', 'Left', 'Right'. The bottom one has its icons in the middle and a small note 'Alignment: Center or Left'. "
        "The Start button is a 2x2 of round dots.",
    "text-size-magnifier.svg": "Two halves. Left, headed 'Text size': the word 'Tickets' written twice, small then large, with an arrow between and a slider underneath; caption 'Bigger words everywhere'. "
        "Right, headed 'Magnifier': a small screen with a large magnifying glass over one corner showing big text; caption 'Zoom in on one part'.",
    "read-and-hear.svg": "Three equal cards in a row (stacked if needed), each with our own simple drawing. 'Narrator': a screen and sound waves, line 'Reads the screen aloud'. "
        "'Live captions': a speaker and a box of text lines, line 'Shows speech as words'. 'Mono audio': one earphone with two arrows joining into it, line 'All sound in both ears'.",
    "ways-to-control.svg": "A simple PC screen in the middle. Four arrows point into it from labelled drawings: a mouse ('Mouse'), a keyboard ('Keyboard'), a microphone ('Voice typing') and a finger on a screen keyboard ('On-screen keyboard').",
}

# A front desk where somebody has changed almost everything about Start and the taskbar.
MESSY_BAR = {"taskbar_side": "right", "taskbar_hide": True, "start_pinned": False, "start_size": "small"}
# A desk that is hard to use: huge zoom, Narrator talking, a jumpy pointer and the buttons swapped.
HARD_DESK = {"magnifier": True, "zoom": 300, "narrator": True, "pointer_speed": 20, "mouse_main": "right"}

L = [
    lesson("your-start-menu-and-taskbar", "Your Start Menu and Taskbar", "Choose what Start shows and where the taskbar sits, and put things back.",
        learn("One desk, many people", "<p>Lots of people use the front desk PC at Moonlight Cinema, and they do not all work the same way. This section shows you how to change Windows to suit the person using it.</p>"
              "<p>These tools are for everybody. You choose them because they help, and you can always change them back.</p>"
              "<p>A school or work PC may block some settings. If a switch is greyed out, ask whoever looks after the PC.</p>"),
        learn("Make Start your own", "<p>Open <strong>Settings</strong>, then <strong>Personalization</strong>, then <strong>Start</strong>.</p>"
              + table(["Setting", "What you can choose"], ["Start menu size", "Automatic (default), Small or Large"], ["Pinned", "Show or hide your pinned apps"], ["Recent", "Show or hide recent files"], ["All", "Show or hide the list of every app"])
              + "<p>Hiding <strong>Recent</strong> is handy on a shared desk, so file names are not on show.</p>"
              "<p>These choices are newer, so your own PC may not have all of them yet.</p>",
              image=pic("taskbar-places.svg", "The taskbar shown along the bottom, top, left and right edges of a screen."),
              cheat=cheat(("Settings > Personalization > Start", "Size and sections of the Start menu"))),
        learn("Move the taskbar", "<p>Now open <strong>Personalization</strong>, then <strong>Taskbar</strong>. Under <strong>Taskbar behaviors</strong> you can change where it is and how it acts.</p><!--term-->"
              + bullets("<strong>Taskbar alignment</strong>: icons in the Center or at the Left.", "<strong>Taskbar position</strong>: Bottom, Top, Left or Right.", "<strong>Small taskbar size</strong>: more room for windows.",
                        "<strong>Automatically hide the taskbar</strong>: it comes back when you point at the edge.")
              + "<p>Moving or shrinking the taskbar is new, so your own PC may not offer it yet. Some choices only work when the taskbar is at the top or bottom.</p>",
              terms=[term("Alignment", "Which part of the taskbar the icons line up in.", "Center or Left")],
              cheat=cheat(("Settings > Personalization > Taskbar", "Move, shrink or hide the taskbar"))),
        learn("Try it: move things about", "<p>Change the look, then change it back. Nothing here can break.</p>"
              + steps("Open <strong>Settings</strong>, <strong>Personalization</strong>, <strong>Taskbar</strong>.", "Set <strong>Taskbar alignment</strong> to <strong>Left</strong>.", "Set <strong>Taskbar position</strong> to <strong>Top</strong>, then look where Start opens.", "Put both back as you like them."),
              win={}),
        task("Your turn: Noor's way of working", "<p>Noor works mornings at the desk. She has asked for three things:</p>"
             + steps("Taskbar icons on the <strong>left</strong>.", "A <strong>large</strong> Start menu.", "No <strong>Recent</strong> files on show in Start."),
             {}, [("set", {"key": "taskbar_align", "value": "left"}), ("set", {"key": "start_size", "value": "large"}), ("set", {"key": "start_recent", "value": False})],
             [check("is", "Taskbar icons line up on the left", "Look on the Taskbar page of Personalization for the alignment list.", what="set.taskbar_align", is_="left"),
              check("is", "The Start menu is large", "Look on the Start page of Personalization for the size list.", what="set.start_size", is_="large"),
              check("is", "Recent is hidden", "One of the switches on the Start page controls the recent files.", what="set.start_recent", is_=False)],
             ["Open Settings, Personalization, Taskbar.", "Choose Left for Taskbar alignment.", "Go back and open Start.", "Choose Large for Start menu size.", "Turn Recent off."],
             "Two different pages under Personalization: Taskbar and Start."),
        quiz("The taskbar has vanished, but it slides into view when you point at the bottom edge. What is going on?",
             ["It is set to hide itself automatically", "It has been removed from this computer", "The screen has been switched to sleep", "The apps on it have all been unpinned"],
             "Automatically hide the taskbar tucks it away until you point at or tap the edge. Turn the switch off to keep it on show."),
        task("Fix it: where did everything go?", "<p>A visitor's child has been playing with the settings. Noor wants the usual desk back:</p>"
             + steps("The taskbar along the <strong>bottom</strong>, and always on show.", "<strong>Pinned</strong> apps back in Start.", "Start menu size back to <strong>Automatic</strong>."),
             {"set": MESSY_BAR},
             [("set", {"key": "taskbar_side", "value": "bottom"}), ("set", {"key": "taskbar_hide", "value": False}), ("set", {"key": "start_pinned", "value": True}), ("set", {"key": "start_size", "value": "auto"})],
             [check("is", "The taskbar is at the bottom", "Open the Taskbar page and check its position.", what="set.taskbar_side", is_="bottom"),
              check("is", "The taskbar stays on show", "One switch on the Taskbar page makes it hide. Turn that one off.", what="set.taskbar_hide", is_=False),
              check("is", "Pinned apps show in Start", "Open the Start page and check the section switches.", what="set.start_pinned", is_=True),
              check("is", "Start menu size is Automatic", "The size list is at the top of the Start page.", what="set.start_size", is_="auto")],
             ["Open Settings, Personalization, Taskbar.", "Choose Bottom for Taskbar position.", "Turn off Automatically hide the taskbar.", "Open the Start page.", "Turn Pinned on.", "Choose Automatic for Start menu size."],
             "Fix the taskbar first. It may be hiding at an edge you do not expect."),
        learn("What you know now", "<p>You can set up Start and the taskbar for the person at the desk, and put them back.</p>",
              remember=["Settings, Personalization holds both the Start and Taskbar pages.", "The taskbar can move, shrink or hide.", "Changing the look never deletes apps or files."]),
    ),
    lesson("bigger-text-and-magnifier", "Bigger Text and Magnifier", "Make words larger everywhere, or zoom in on one part of the screen.",
        learn("Two ways to see better", "<p>Mr Lee, who helps with the foyer lights, finds small print hard to read. Windows has two different answers.</p><!--term--><!--term-->"
              + table(["Tool", "What changes", "Good when"], ["Text size", "Words get bigger and stay that way", "You want easier reading all day"], ["Magnifier", "Part of the screen is zoomed", "You need a close look now and then"])
              + "<p>There are others too, such as <strong>Scale</strong>, which you met in Section 7. It makes apps and icons bigger as well as text.</p>",
              terms=[term("Text size", "A setting that makes the words on screen bigger."), term("Magnifier", "A tool that zooms in on part of the screen.")],
              image=pic("text-size-magnifier.svg", "Text size makes all words bigger, and Magnifier zooms in on one part of the screen.")),
        learn("Change the text size", "<p>Open <strong>Settings</strong>, <strong>Accessibility</strong>, <strong>Text size</strong>. Accessibility means making things usable by as many people as possible.</p><!--term-->"
              + steps("Move the <strong>Text size</strong> slider.", "Read the sample line to check.", "Select <strong>Apply</strong>.")
              + "<p>Very large text can push buttons off a small screen. If that happens, scroll, or slide it back a little.</p>",
              terms=[term("Accessibility", "Features that help more people use a device.", "Larger text")],
              cheat=cheat(("Settings > Accessibility > Text size", "Slide, then Apply"))),
        learn("Try it: the Magnifier", "<p>On a keyboard, <strong>Win + Plus</strong> starts Magnifier and <strong>Win + Esc</strong> closes it. Here, use the <strong>Keys</strong> button.</p>"
              + steps("Press <strong>Keys</strong>, then <strong>Win + Plus</strong>.", "Press <strong>Win + Plus</strong> again to zoom further.", "Use the arrows on the Magnifier bar to look around.", "Press <strong>Win + Esc</strong> to stop."),
              win={}, cheat=cheat(("Win + Plus", "Starts Magnifier or zooms in"), ("Win + Esc", "Closes Magnifier"))),
        quiz("Someone wants to check one tiny number on a poster proof, then carry on as normal. What fits best?",
             ["Magnifier, then close it when you finish", "Text size at its largest setting all day", "A smaller taskbar to give more room", "A restart to make the screen clearer"],
             "Magnifier gives a quick close look and goes away again. Text size changes the words everywhere until you set it back."),
        task("Your turn: ready for Mr Lee", "<p>Mr Lee will use the desk for ten minutes to check the light orders. Set the <strong>text size</strong> to somewhere from <strong>125%</strong> to <strong>175%</strong>, and apply it.</p>",
             {}, [("set", {"key": "text_size", "value": 150})],
             [check("is", "Text size is between 125% and 175%", "Open Text size under Accessibility, move the slider into that range and select Apply.", what="set.text_size", min=125, max=175)],
             ["Open Settings.", "Open Accessibility, then Text size.", "Move the slider to 150%.", "Select Apply."],
             "Moving the slider is not enough on its own. Look for the button under it."),
        task("Your turn: zoom to check a price", "<p>Omar cannot read the small print on the price list. Open the file <strong>Prices</strong> in OneDrive, then turn on <strong>Magnifier</strong> so it is zoomed to at least <strong>150%</strong>.</p>",
             {}, [("open", {"app": "notepad", "path": "OneDrive/Prices.txt"}), ("magnify", {"to": 200})],
             [check("window", "The price list is open", "Open File Explorer, go to OneDrive and double-click Prices.", app="notepad", path="OneDrive/Prices.txt"),
              check("is", "Magnifier is on", "Start Magnifier with Win + Plus under the Keys button, or from Accessibility in Settings.", what="set.magnifier", is_=True),
              check("is", "The zoom is at least 150%", "Zoom in further with the plus button on the Magnifier bar.", what="set.zoom", min=150, given=True)],
             ["Open File Explorer and choose OneDrive.", "Double-click Prices.", "Press Keys, then Win + Plus."], "Open the file first. It is easier before the screen is zoomed."),
        learn("What you know now", "<p>You can choose between bigger words and a zoom.</p>",
              remember=["Text size: bigger words that stay.", "Magnifier: Win + Plus to zoom, Win + Esc to stop.", "Scale makes apps and icons bigger too."]),
    ),
    lesson("hear-it-or-read-it", "Hear It or Read It", "Have the screen read aloud, turn speech into captions and join both sound channels.",
        learn("Sound and words", "<p>Some people want to hear what is on the screen. Others want to read what is being said. Windows can do both.</p><!--term--><!--term-->"
              + table(["Feature", "Turns this", "Into this"], ["Narrator", "Text and buttons on screen", "Spoken words"], ["Live captions", "Speech in a video or call", "Words on screen"])
              + "<p>Live captions do not cover every language, so check what your own PC offers.</p>",
              terms=[term("Narrator", "A tool that reads the screen aloud."), term("Live captions", "Speech shown as words on screen while it plays.")],
              image=pic("read-and-hear.svg", "Narrator reads the screen aloud, live captions show speech as words and mono audio puts all sound in both ears.")),
        learn("Narrator: on and off", "<p>Press <strong>Win + Ctrl + Enter</strong> to start Narrator, and the same keys to stop it. There is also a switch in <strong>Settings</strong>, <strong>Accessibility</strong>, <strong>Narrator</strong>.</p>"
              "<p>If a PC suddenly starts talking, somebody has probably pressed those keys by accident.</p>"
              "<p>The practice Narrator makes no sound. It writes the words it would say in a bar at the top.</p>",
              cheat=cheat(("Win + Ctrl + Enter", "Starts or stops Narrator"))),
        learn("Try it: captions and Narrator", "<p>Try both on the practice PC.</p>"
              + steps("Open <strong>quick settings</strong> with <strong>Win + A</strong> and turn on <strong>Live captions</strong>.", "Open <strong>Media Player</strong> and watch the caption bar.", "Press <strong>Keys</strong>, then <strong>Win + Ctrl + Enter</strong>.", "Press the Tab key and read what Narrator would say. Then turn it off."),
              win={}, cheat=cheat(("Win + A > Live captions", "Shows speech as words"))),
        quiz("A helper has a film trailer playing but cannot hear the words over the popcorn machine. What should they turn on?",
             ["Live captions, to read the words", "Narrator, to read the whole screen", "Night light, to warm the colours", "Sticky keys, to hold keys down"],
             "Live captions write out speech as it plays. Narrator reads the screen itself, which is a different job."),
        learn("One ear? Use mono", "<p>Stereo sound sends some things to the left and some to the right. With <strong>mono audio</strong>, both sides play the whole sound.</p><!--term-->"
              "<p>This helps someone who hears better on one side, or who shares a pair of earphones. You will find it in <strong>Settings</strong>, <strong>System</strong>, <strong>Sound</strong>.</p>",
              terms=[term("Mono audio", "The same full sound in both ears.")], cheat=cheat(("Settings > System > Sound > Mono audio", "Same sound in both ears"))),
        task("Your turn: a caption for the foyer", "<p>Noor plays the trailer in the foyer with visitors who cannot all hear it. She also wears just one earphone at the desk.</p>"
             + steps("Turn on <strong>live captions</strong>.", "Turn on <strong>mono audio</strong>.", "Open <strong>trailer</strong> from Downloads in Media Player."),
             {}, [("set", {"key": "captions", "value": True}), ("set", {"key": "mono", "value": True}), ("open", {"app": "player", "path": "Downloads/trailer.mp4"})],
             [check("is", "Live captions are on", "Look in quick settings, or under Accessibility in Settings.", what="set.captions", is_=True),
              check("is", "Mono audio is on", "Find the sound page under System in Settings.", what="set.mono", is_=True),
              check("window", "The trailer is open in Media Player", "Open File Explorer, go to Downloads and double-click the trailer.", app="player", path="Downloads/trailer.mp4")],
             ["Press Keys, then Win + A.", "Select Live captions.", "Open Settings, System, Sound.", "Turn Mono audio on.", "Open File Explorer, choose Downloads and double-click trailer."],
             "Captions have a quick settings button. Mono lives with the sound settings."),
        learn("What you know now", "<p>You can swap between sound and words to suit the person.</p>",
              remember=["Narrator reads the screen: Win + Ctrl + Enter.", "Live captions show speech as words.", "Mono audio puts all the sound in both ears."]),
    ),
    lesson("mouse-keyboard-and-voice", "Mouse, Keyboard and Voice", "Change the pointer and buttons, press keys one at a time and type by talking or tapping.",
        learn("Many ways to control a PC", "<p>Omar is left-handed. Noor hurt a finger and types with one hand. A visitor finds the pointer hard to spot. Windows can adjust for each of them.</p>"
              "<p>No one has to explain why they want a setting. Ask what would help, then change that.</p>",
              image=pic("ways-to-control.svg", "A PC can be controlled by mouse, keyboard, voice and an on-screen keyboard.")),
        learn("The mouse and the pointer", table(["Want", "Where in Settings"], ["Swap the two buttons", "Bluetooth &amp; devices, Mouse, Primary mouse button"], ["Slower or faster pointer", "Bluetooth &amp; devices, Mouse, pointer speed"], ["A bigger pointer", "Accessibility, Mouse pointer and touch"])
              + "<!--term--><p>The <strong>primary</strong> button is the one that selects and opens. Choosing <strong>Right</strong> suits many left-handed people.</p>",
              terms=[term("Pointer", "The arrow that moves when you move the mouse.")],
              cheat=cheat(("Accessibility > Mouse pointer and touch", "Make the pointer bigger"), ("Mouse > Primary mouse button", "Swap left and right"))),
        learn("Keys without stretching", "<p>A shortcut such as Win + L needs two keys at once. With <strong>sticky keys</strong> on, you can press them one after the other.</p><!--term-->"
              "<p>The <strong>on-screen keyboard</strong> lets you type by clicking or tapping. Both switches are in <strong>Settings</strong>, <strong>Accessibility</strong>, <strong>Keyboard</strong>.</p><!--term-->",
              terms=[term("Sticky keys", "Press shortcut keys one at a time."), term("On-screen keyboard", "A keyboard on the screen that you click or tap.")],
              cheat=cheat(("Accessibility > Keyboard", "Sticky keys and on-screen keyboard"))),
        learn("Try it: type by talking", "<p><strong>Voice typing</strong> writes what you say. Press <strong>Win + H</strong> with the cursor in a text box.</p><!--term-->"
              "<p>The practice PC never uses your microphone. You pick or type the words instead.</p>"
              + steps("Open <strong>Notepad</strong>.", "Press <strong>Keys</strong>, then <strong>Win + H</strong>.", "Choose a sentence and watch it appear."),
              win={}, terms=[term("Voice typing", "Speaking to put text on the screen.")], cheat=cheat(("Win + H", "Opens voice typing"))),
        quiz("Noor can only use one hand today and wants to lock the PC with Win + L. What helps most?",
             ["Sticky keys, so each key is pressed in turn", "A bigger pointer, so the arrow is clearer", "Mono audio, so both ears hear the same", "Night light, so the screen looks warmer"],
             "Sticky keys holds the first key for you, so there is no need to press two keys together."),
        task("Your turn: set the desk for Omar", "<p>Omar is covering the desk. Omar is left-handed and likes a pointer that is easy to see.</p>"
             + steps("Make <strong>Right</strong> the primary mouse button.", "Make the mouse pointer <strong>bigger</strong>: size 3 or more.", "Turn on the <strong>on-screen keyboard</strong>."),
             {}, [("set", {"key": "mouse_main", "value": "right"}), ("set", {"key": "pointer_size", "value": 4}), ("set", {"key": "onscreen_keyboard", "value": True})],
             [check("is", "The right button is the primary one", "Look on the Mouse page under Bluetooth & devices.", what="set.mouse_main", is_="right"),
              check("is", "The pointer is size 3 or more", "Look under Accessibility for the mouse pointer and move the size slider.", what="set.pointer_size", min=3),
              check("is", "The on-screen keyboard is on", "Look on the Keyboard page under Accessibility.", what="set.onscreen_keyboard", is_=True)],
             ["Open Settings, Bluetooth & devices, Mouse.", "Choose Right for Primary mouse button.", "Open Accessibility, Mouse pointer and touch.", "Set Size to 4.", "Open Accessibility, Keyboard.", "Turn On-screen keyboard on."],
             "Three pages: Mouse, Mouse pointer and touch, and Keyboard."),
        task("Your turn: a spoken stock note", "<p>Noor's hands are full. Put the sentence <strong>Please order more popcorn.</strong> into a new Notepad note using <strong>voice typing</strong>. Save it in Documents as <strong>Voice note</strong>.</p>",
             {}, [("open", {"app": "notepad"}), ("voice_type", {"text": "Please order more popcorn. "}), ("note_save_as", {"path": "Documents/Voice note.txt"})],
             [check("did", "You used voice typing", "With Notepad in front, press Win + H under the Keys button and choose the sentence.", act="voice_type"),
              check("file", "Voice note is saved in Documents with the sentence", "Use Save as, choose Documents and name it Voice note.", path="Documents/Voice note.txt", has="Please order more popcorn")],
             ["Open Notepad.", "Press Keys, then Win + H.", "Choose Please order more popcorn.", "Open File, then Save as.", "Choose Documents, type Voice note and select Save."],
             "Say it first, then save. Voice typing is Win + H."),
        learn("What you know now", "<p>You can change how the PC is controlled, so more people can use the desk comfortably.</p>",
              remember=["Mouse buttons and pointer size can change.", "Sticky keys: one key at a time.", "Win + H types what you say."]),
    ),
    lesson("windows-section-8-quiz-and-project", "Section 8 Quiz and Project", "Check what you know, then set up the desk for a new helper.",
        quiz("Which page do you open to move the taskbar to the top?",
             ["Personalization, then Taskbar", "Accessibility, then Text size", "System, then Sound and volume", "Bluetooth and devices, then Mouse"],
             "The Taskbar page holds alignment, position, size and hiding."),
        quiz("Which keys close the Magnifier?", ["Win + Esc", "Win + H", "Win + L", "Alt + Tab"], "Win + Plus zooms in and Win + Esc closes Magnifier."),
        quiz("What is the difference between Narrator and live captions?",
             ["Narrator speaks the screen, captions write speech", "Narrator writes speech, captions speak the screen", "Both of them only make the words on screen larger", "Both of them only work when the internet is off"],
             "Narrator turns the screen into sound. Live captions turn sound into words."),
        quiz("A visitor hears well in one ear only. Which setting helps them with earphones?",
             ["Mono audio", "Night light", "Dark mode", "Energy saver"], "Mono audio sends the whole sound to both sides."),
        quiz("A shared desk should not show recent file names in Start. What do you turn off?",
             ["The Recent section of Start", "The All section of Start", "The search box on the taskbar", "The clock in the system tray"],
             "Turning off Recent hides the list. The files themselves stay where they are."),
        quiz("Where is the choice that suits many left-handed mouse users?",
             ["Primary mouse button", "Taskbar alignment", "Start menu size", "Colour filters"], "Setting the primary button to Right swaps the jobs of the two buttons."),
        task("Project: a comfortable desk", "<p>A new weekend helper, Sam, starts today. Somebody left the desk very awkward to use. Fix it, then set it up for Sam.</p>"
             + steps("Turn <strong>Magnifier</strong> and <strong>Narrator</strong> off.", "The pointer is racing. Set <strong>pointer speed</strong> to between 6 and 12.", "Make <strong>Left</strong> the primary mouse button again.",
                     "Sam likes larger words: set <strong>text size</strong> to at least 125%.", "Sam uses captions: turn <strong>live captions</strong> on."),
             {"set": HARD_DESK},
             [("magnify", {"to": "off"}), ("narrate", {"on": False}), ("set", {"key": "pointer_speed", "value": 10}), ("set", {"key": "mouse_main", "value": "left"}),
              ("set", {"key": "text_size", "value": 125}), ("set", {"key": "captions", "value": True})],
             [check("is", "Magnifier is off", "Use Win + Esc under the Keys button.", what="set.magnifier", is_=False),
              check("is", "Narrator is off", "The keys that start Narrator also stop it.", what="set.narrator", is_=False),
              check("is", "Pointer speed is between 6 and 12", "Look on the Mouse page under Bluetooth & devices.", what="set.pointer_speed", min=6, max=12),
              check("is", "The left button is the primary one", "Look at the primary button list on the Mouse page.", what="set.mouse_main", is_="left"),
              check("is", "Text size is at least 125%", "Change Text size under Accessibility and select Apply.", what="set.text_size", min=125),
              check("is", "Live captions are on", "Use quick settings or the Captions page.", what="set.captions", is_=True)],
             ["Press Keys, then Win + Esc.", "Press Keys, then Win + Ctrl + Enter.", "Open Settings, Bluetooth & devices, Mouse.", "Set the pointer speed to 10.", "Choose Left for Primary mouse button.",
              "Open Accessibility, Text size, set 125% and select Apply.", "Press Keys, then Win + A and turn on Live captions."],
             "Stop the noisy and zoomed things first. The rest is easier after that.", project=True),
        learn("Section 8 done", "<p>You can shape Windows around the person using it. The next section is about keeping that person, and the cinema, safe.</p>",
              remember=["Ask what would help before you change anything.", "Accessibility tools are for everybody.", "Put shared settings back when you finish."]),
    ),
]
if __name__ == "__main__":
    write(8, L)
