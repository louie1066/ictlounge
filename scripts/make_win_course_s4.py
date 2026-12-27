"""Windows 11 course, Section 4: Everyday Settings. See win_course_lib.py."""
from win_course_lib import *

# The diagrams of this section: file name in images/windows-course/ -> drawing brief. Own drawings only, 640x480,
# text 17px or more, no Microsoft logos, icons or wallpapers.
PICTURES = {
    "settings-layout.svg": "A settings window in two columns. Left: a box 'Find a setting' and a list of six categories with simple symbols (System, Bluetooth & devices, Network & internet, "
        "Personalization, Apps, Accounts). Right: a heading 'System' and four rows (Display, Sound, Notifications, Storage). Labels: 'Search', 'Categories', 'Pages'.",
    "quick-settings-panel.svg": "A small panel above the right end of a taskbar: a 3 by 2 grid of round-cornered buttons (Wi-Fi, Bluetooth, Airplane mode, Energy saver, Night light, Accessibility), "
        "then two sliders with a sun and a speaker symbol. An arrow from the taskbar's network and speaker symbols to the panel, labelled 'Click here'.",
    "light-and-dark.svg": "The same small desktop twice, side by side: one window in light colours labelled 'Light', one in dark colours labelled 'Dark'. Under them a row of six round colour dots labelled 'Accent colour'.",
    "do-not-disturb.svg": "Left: a message banner popping up over a screen, labelled 'Normal'. Right: the same screen with no banner, a crossed bell beside the clock and a small stack of waiting messages "
        "labelled 'Do not disturb: messages wait in the list'.",
}

PASS = {"notes": [{"id": 1, "app": "mail", "title": "Noor", "text": "Staff Wi-Fi is Moonlight-Staff. The password is popcorn2026."}]}
NOISY = {"notes": [{"id": 1, "app": "store", "title": "Updates ready", "text": "Some apps have updates."},
                   {"id": 2, "app": "mail", "title": "Omar", "text": "We need more cups."},
                   {"id": 3, "app": "store", "title": "New game", "text": "Try something new today."}]}


def page(name):
    return [["settings", {"page": name}]]


L = [
    lesson("find-your-way-in-settings", "Find Your Way in Settings", "Open Settings, move between its pages and search for what you need.",
        learn("The control room", "<p>The doors open at 7. The front desk PC has to be ready for the <strong>evening show</strong>, so you will change some settings.</p>"
              "<p><strong>Settings</strong> is the app where you change how the PC works and looks. Open it from Start, or press <strong>Win + I</strong> (under <strong>Keys</strong> on the practice PC).</p><!--term-->",
              terms=[term("Settings", "The app where you change how Windows looks and behaves.", "Win + I")],
              cheat=cheat(("Win + I", "Opens Settings"))),
        learn("Groups, then pages", "<p>The left side lists <strong>categories</strong>. Click one to see its pages, then click a page. The back arrow takes you out again.</p><!--term--><!--term-->"
              + table(["Category", "Look there for"], ["System", "Screen, sound, notifications, storage"], ["Network & internet", "Wi-Fi and airplane mode"], ["Personalization", "Background, colours, taskbar"], ["Accessibility", "Making the PC easier to see and hear"])
              + "<p>On a narrow screen the list of categories is a page of its own.</p>",
              terms=[term("Category", "A group of related settings.", "System"), term("Back arrow", "The button that returns you to the previous page.")],
              image=pic("settings-layout.svg", "The Settings window with search and categories on the left and pages on the right.")),
        learn("Or just search", "<p>Not sure where something lives? Type a word such as <strong>mouse</strong> in <strong>Find a setting</strong> at the top left, then pick a result. You can also type it into Start.</p>",
              cheat=cheat(("Find a setting", "Searches all of Settings"))),
        learn("Try it: explore", "<p>Look round. Nothing here can hurt a real PC.</p>"
              + steps("Open <strong>Settings</strong>.", "Visit <strong>System</strong>, then <strong>Display</strong>.", "Go back.", "Search for <strong>mouse</strong> and open the result."),
              win={}),
        quiz("You want to change the desktop background. Which category do you open?",
             ["Personalization", "Accounts", "Apps", "Network & internet"],
             "Personalization is about looks: background, colours, Start and the taskbar."),
        task("Find out: about this PC", "<p>Noor needs the name of this PC for a label. Open the page that shows it: <strong>System</strong>, then <strong>About</strong>.</p>",
             {}, [("open", {"app": "settings", "page": "system/about"})],
             [check("is", "The About page is open", "Open Settings, choose System and look at the bottom of the list.", what="wins[app=settings].data.page", is_="system/about")],
             ["Open Start and click Settings.", "Click System.", "Click About."], "It is the last page under System."),
        task("Your turn: tidy up by itself", "<p>The PC is short of space. Turn on <strong>Storage Sense</strong>, which clears leftover files by itself. Try finding it with the search box.</p>",
             {}, [("set", {"key": "storage_sense", "value": True})],
             [check("is", "Storage Sense is on", "Search for storage in Find a setting, open the Storage page and switch Storage Sense on.", what="set.storage_sense", is_=True)],
             ["Open Settings.", "Type storage in Find a setting.", "Open Storage.", "Switch Storage Sense on."], "It lives on the Storage page, under System."),
        learn("What you know now", "<p>You can find any setting, even one you have never seen.</p>",
              remember=["Win + I opens Settings.", "Categories on the left, pages on the right.", "Find a setting saves hunting."]),
    ),
    lesson("wi-fi-sound-and-brightness", "Wi-Fi, Sound and Brightness", "Get online and set the volume and screen for a dark cinema foyer.",
        learn("Quick settings", "<p>You do not always need the Settings app. Click the network and speaker symbols on the taskbar, or press <strong>Win + A</strong>, to open <strong>quick settings</strong>.</p><!--term-->"
              "<p>There are buttons for things you switch often, and sliders for <strong>volume</strong> and <strong>brightness</strong>. A desktop PC with a separate screen may have no brightness slider.</p><!--term--><!--term-->",
              terms=[term("Quick settings", "A small panel for the things you change often.", "Win + A"), term("Volume", "How loud the sound is."), term("Brightness", "How much light the screen gives out.")],
              image=pic("quick-settings-panel.svg", "Quick settings panel with buttons and sliders, opened from the right end of the taskbar."),
              cheat=cheat(("Win + A", "Opens quick settings"))),
        learn("Join a network", "<p><strong>Wi-Fi</strong> connects a PC to the internet without a cable. In quick settings, press the small arrow beside Wi-Fi, choose your network, type the password and press <strong>Connect</strong>.</p><!--term-->"
              "<p>A network with no password is open to anyone. Do not send private things over it.</p>",
              terms=[term("Wi-Fi", "A wireless way to connect to a network and the internet.")],
              cheat=cheat(("Network security key", "Another name for the Wi-Fi password"))),
        learn("Try it: slide and switch", "<p>Experiment with the panel.</p>"
              + steps("Open quick settings from the taskbar.", "Drag the <strong>volume</strong> slider, then press the speaker button to mute.", "Drag the <strong>brightness</strong> slider.", "Open the Wi-Fi arrow and look at the list."),
              win={}),
        quiz("You are offered a network with no password in a cafe. What is the safest idea?",
             ["Do not send anything private over it", "Type your own PC PIN in to protect it", "Turn the brightness down while using it", "Tell the other customers your password"],
             "An open network is not private. Keep bank details and passwords for a network you trust."),
        task("Your turn: foyer levels", "<p>For the foyer, set the <strong>volume</strong> between <strong>20 and 40</strong> and the <strong>brightness</strong> to <strong>85 or more</strong>. Use quick settings or the Settings app, whichever you like.</p>",
             {}, [("set", {"key": "volume", "value": 30}), ("set", {"key": "brightness", "value": 90})],
             [check("is", "The volume is between 20 and 40", "Move the volume slider until the number is from 20 to 40.", what="set.volume", min=20, max=40),
              check("is", "The brightness is 85 or more", "Drag the brightness slider further to the right.", what="set.brightness", min=85)],
             ["Open quick settings.", "Drag the volume slider to about 30.", "Drag the brightness slider to about 90."], "The sliders are at the bottom of the panel."),
        task("Fix it: wrong network, no sound", "<p>Someone joined the open network <strong>Cafe-Free</strong> and muted the PC. Join <strong>Moonlight-Staff</strong> and turn sound back on. The password is in Noor's message.</p>",
             {"state": {**PASS, "net": {"wifi": "Cafe-Free", "last": "Cafe-Free"}}, "set": {"mute": True}},
             [("wifi_join", {"name": "Moonlight-Staff", "pass": "popcorn2026"}), ("set", {"key": "mute", "value": False})],
             [check("is", "You are on the staff network", "Read Noor's message behind the clock, then join Moonlight-Staff from quick settings.", what="net.wifi", is_="Moonlight-Staff"),
              check("is", "The sound is no longer muted", "Press the speaker button in quick settings.", what="set.mute", is_=False)],
             ["Click the clock and read the password.", "Open quick settings and press the Wi-Fi arrow.", "Choose Moonlight-Staff, type the password and press Connect.", "Go back and press the speaker button."],
             "Type the password exactly, with no capital letters."),
        learn("What you know now", "<p>The PC is online and at a sensible volume.</p>",
              remember=["Win + A opens quick settings.", "Join Wi-Fi with the arrow beside its button.", "Open networks are not private."]),
    ),
    lesson("background-colours-and-dark-mode", "Background, Colours and Dark Mode", "Give the PC a look that suits you, and switch to dark mode at night.",
        learn("Your picture", "<p>The <strong>background</strong> is the picture behind your desktop icons. Change it in <strong>Settings</strong>, then <strong>Personalization</strong>, then <strong>Background</strong>. "
              "Or right-click the desktop and choose <strong>Personalize</strong>.</p><!--term-->",
              terms=[term("Background", "The picture behind everything on the desktop.", "Stars")],
              cheat=cheat(("Right-click desktop > Personalize", "Opens the looks settings"))),
        learn("Light or dark", "<p>On the <strong>Colors</strong> page, <strong>Choose your mode</strong> switches between <strong>Light</strong> and <strong>Dark</strong>. Dark mode gives a calmer glow in a dim foyer.</p><!--term--><!--term-->"
              "<p>You can also pick an <strong>accent colour</strong>. Windows uses it for some buttons and highlights.</p>",
              terms=[term("Dark mode", "A look with dark windows and light writing."), term("Accent colour", "The colour used for highlights and some buttons.")],
              image=pic("light-and-dark.svg", "A light desktop and a dark desktop side by side, with accent colour dots below."),
              cheat=cheat(("Colors > Choose your mode", "Light or Dark"))),
        learn("Try it: a new look", "<p>Play with the looks.</p>"
              + steps("Right-click the desktop and choose <strong>Personalize</strong>.", "Open <strong>Background</strong> and try each picture.", "Open <strong>Colors</strong> and try Dark.", "Pick an accent colour."),
              win={}),
        quiz("Which setting changes windows to dark colours with light writing?",
             ["Choose your mode, on the Colors page", "Brightness, on the quick settings panel", "Night light, on the quick settings panel", "Background, on the Background page"],
             "Dark mode changes the colours of windows. Brightness only changes how much light the screen gives."),
        task("Your turn: show night", "<p>Make the desk PC look right for the show: turn on <strong>Dark</strong> mode and use the <strong>Stars</strong> background.</p>",
             {}, [("set", {"key": "theme", "value": "dark"}), ("set", {"key": "background", "value": "stars"})],
             [check("is", "Dark mode is on", "Open Colors under Personalization and choose Dark.", what="set.theme", is_="dark"),
              check("is", "The background is Stars", "Open Background under Personalization and choose Stars.", what="set.background", is_="stars")],
             ["Right-click the desktop and choose Personalize.", "Open Background and choose Stars.", "Go back, open Colors and choose Dark."], "Both are under Personalization."),
        task("Your turn: Omar's colours", "<p>Omar likes <strong>purple</strong>. Set that as the accent colour. Also give the <strong>lock screen</strong> the <strong>Popcorn</strong> picture.</p>",
             {}, [("set", {"key": "accent", "value": "purple"}), ("set", {"key": "lock_picture", "value": "popcorn"})],
             [check("is", "The accent colour is purple", "On the Colors page, choose the purple dot.", what="set.accent", is_="purple"),
              check("is", "The lock screen shows popcorn", "Under Personalization, open Lock screen, not Background.", what="set.lock_picture", is_="popcorn")],
             ["Open Settings, then Personalization.", "Open Colors and click purple.", "Go back, open Lock screen and choose Popcorn."], "The lock screen has a page of its own."),
        learn("What you know now", "<p>The PC has a look of its own.</p>",
              remember=["Personalization holds background and colours.", "Dark mode is under Colors.", "The lock screen picture is separate."]),
    ),
    lesson("notifications-and-do-not-disturb", "Notifications and Do Not Disturb", "Keep pop-ups from interrupting, without missing anything.",
        learn("Little messages", "<p>Apps and Windows send notifications. A banner appears for a moment, and then the message waits behind the clock. Clear the ones you have dealt with, one at a time or with <strong>Clear all</strong>.</p>",
              cheat=cheat(("Win + N", "Opens notifications"), ("Clear all", "Removes every notification"))),
        learn("Hush during the film", "<p><strong>Do not disturb</strong> stops banners popping up. Messages still collect in the list, so you lose nothing.</p><!--term--><!--term-->"
              "<p>Switch it on with the bell at the top of the notifications panel, or under <strong>Settings</strong>, <strong>System</strong>, <strong>Notifications</strong>.</p>"
              "<p>A <strong>focus session</strong> at the bottom of the panel turns it on for a set number of minutes.</p>",
              terms=[term("Do not disturb", "Holds back pop-ups. The messages still arrive."), term("Focus session", "A timed spell of quiet so you can concentrate.", "30 minutes")],
              image=pic("do-not-disturb.svg", "Normally a banner pops up; with do not disturb the messages wait quietly in the list."),
              cheat=cheat(("Do not disturb", "No banners, messages still kept"))),
        learn("Silence one app", "<p>If only one app is noisy, you do not need to quieten everything. On the <strong>Notifications</strong> settings page, each app has its own switch.</p>"),
        learn("Try it: quiet, please", "<p>Three messages are waiting.</p>"
              + steps("Click the clock.", "Close one message with its X.", "Press the bell to turn on do not disturb, and press it again.", "Start a <strong>Focus</strong> session, then stop it."),
              win={"state": NOISY}),
        quiz("Do not disturb is on and a message arrives. What happens to it?",
             ["It waits quietly in the list", "It is deleted straight away", "It plays twice as loudly", "It is sent back to the sender"],
             "Only the pop-up is held back. You can read the message later."),
        task("Your turn: show is starting", "<p>Turn on <strong>Do not disturb</strong> and clear <strong>all</strong> the waiting messages.</p>",
             {"state": NOISY}, [("set", {"key": "dnd", "value": True}), ("note_clear", {"id": "all"})],
             [check("is", "Do not disturb is on", "Open notifications and press the bell button, or use the Notifications page in Settings.", what="set.dnd", is_=True),
              check("is", "No messages are waiting", "Use Clear all in the notifications panel.", what="notes", len=0)],
             ["Click the clock.", "Press the bell button.", "Press Clear all."], "Both are in the panel behind the clock."),
        task("Your turn: only the shop is noisy", "<p>The <strong>Microsoft Store</strong> keeps sending adverts. Turn off notifications for that app only. Mail must still get through.</p>",
             {"state": NOISY}, [("set", {"key": "notify_store", "value": False})],
             [check("is", "Microsoft Store notifications are off", "Open Settings, System, Notifications and switch off the Store's own switch.", what="set.notify_store", is_=False),
              check("is", "Mail can still send notifications", "Turn the Mail switch back on.", what="set.notify_mail", is_=True, given=True),
              check("is", "Notifications as a whole are still on", "Only the Store's switch should be off. Turn the main one back on.", what="set.notify", is_=True, given=True)],
             ["Open Settings.", "Click System, then Notifications.", "Switch off Microsoft Store."], "Each app has its own switch further down the page."),
        learn("What you know now", "<p>You decide what may interrupt you.</p>",
              remember=["Messages wait behind the clock.", "Do not disturb hides pop-ups only.", "Each app can be switched off on its own."]),
    ),
    lesson("windows-section-4-quiz-and-project", "Section 4 Quiz and Project", "Check what you know, then get the PC ready for the evening show.",
        quiz("Which keys open the Settings app?", ["Win + I", "Win + A", "Win + N", "Win + E"], "Win + I opens Settings. A is quick settings, N is notifications and E is File Explorer."),
        quiz("You do not know which page a setting is on. What is the best thing to do?",
             ["Type a word in Find a setting", "Open every page one at a time", "Restart the PC and look again", "Change the desktop background"],
             "Search goes through all the pages for you."),
        quiz("Where can you change volume and brightness quickly?",
             ["In the quick settings panel", "In the Recycle Bin window", "In the File Explorer list", "In the Notepad File menu"],
             "Quick settings has sliders for both, if your PC can change its brightness."),
        quiz("What does dark mode change?",
             ["The colours of windows and menus", "The speed of the internet link", "The number of files you can keep", "The length of your sign-in PIN"],
             "Dark mode is only a look. It does not change your files or your network."),
        quiz("A network has no password. What does that mean?",
             ["Anyone nearby can join it", "Only staff are able to join it", "It cannot reach the internet", "It keeps everything you do secret"],
             "Open networks are not private, so be careful what you send."),
        quiz("What is the difference between clearing a message and Do not disturb?",
             ["Clearing removes it; do not disturb only hides pop-ups", "Clearing hides pop-ups; do not disturb deletes messages", "Both of them delete the app that sent the message", "Both of them turn off the Wi-Fi until you sign in again"],
             "Clearing gets rid of a message you have finished with. Do not disturb keeps new ones quiet."),
        task("Project: ready for the show", "<p>Get the front desk PC ready for tonight.</p>"
             + steps("Join <strong>Moonlight-Staff</strong>. Noor's message has the password.", "Set the volume between <strong>20 and 40</strong> and the brightness between <strong>40 and 60</strong>.",
                     "Turn on <strong>Dark</strong> mode and use the <strong>Stars</strong> background.", "Turn on <strong>Do not disturb</strong>.", "Clear all the messages."),
             {"state": {**PASS, "net": {"wifi": "Moonlight-Guest", "last": "Moonlight-Guest"}}},
             [("wifi_join", {"name": "Moonlight-Staff", "pass": "popcorn2026"}), ("set", {"key": "volume", "value": 30}), ("set", {"key": "brightness", "value": 50}),
              ("set", {"key": "theme", "value": "dark"}), ("set", {"key": "background", "value": "stars"}), ("set", {"key": "dnd", "value": True}), ("note_clear", {"id": "all"})],
             [check("is", "The PC is on Moonlight-Staff", "Read the password in Noor's message, then join the staff network.", what="net.wifi", is_="Moonlight-Staff"),
              check("is", "The volume is between 20 and 40", "Set the volume slider again.", what="set.volume", min=20, max=40),
              check("is", "The brightness is between 40 and 60", "Set the brightness slider near the middle.", what="set.brightness", min=40, max=60),
              check("is", "Dark mode is on", "Look on the Colors page.", what="set.theme", is_="dark"),
              check("is", "The background is Stars", "Look on the Background page.", what="set.background", is_="stars"),
              check("is", "Do not disturb is on", "Use the bell button behind the clock.", what="set.dnd", is_=True),
              check("is", "All messages are cleared", "Clear them last, after you have the password.", what="notes", len=0)],
             ["Click the clock and note the password.", "Open quick settings, join Moonlight-Staff and set both sliders.", "Open Settings, Personalization and set Stars and Dark.", "Click the clock, press the bell, then Clear all."],
             "Read the message before you clear it.", project=True),
        learn("Section 4 done", "<p>The lights go down and the desk PC is ready. That is the end of the Basic level: you can use Windows for everyday jobs. In Section 5 you will find and organise things faster.</p>"
              "<p>On your own PC, try dark mode and see which you like.</p>",
              remember=["Settings and quick settings change how the PC works.", "Search finds a setting fast.", "Do not disturb keeps a show quiet."]),
    ),
]
if __name__ == "__main__":
    write(4, L)
