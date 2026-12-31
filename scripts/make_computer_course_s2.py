"""Computer Essentials Basic, Section 2: Set Up and Switch On. See computer_course_lib.py."""
from computer_course_lib import *

# The pictures of this section: file name in images/computer-course/ -> drawing brief. Own drawings only, 640x480, text 20px or more,
# no real logos, no arrows through boxes, no text on lines. "section-2" is the brief for the 480x340 section picture.
PICTURES = {
    "safe-desk-2.svg": "A side view of an adult sitting well at a sturdy desk with a desktop PC. The back is held by the chair, shoulders are low, "
        "elbows are bent with the keyboard a little below elbow height, wrists are straight and feet are flat on the floor. The top of the screen is level "
        "with the eyes, about an arm's length away. The computer case stands with clear space around its air vents. A window with a plant is off to "
        "one side. No drink on the desk. Short labels beside the drawing: 'Top of screen just below eye level', 'An arm's length', 'Straight wrists', "
        "'Feet flat', 'Space for air'.",
    "plugs-side-by-side.svg": "Six large cable plugs seen end on and slightly from the side, in two rows of three, each with its name below: "
        "'USB-A' (flat rectangle), 'USB-C' (small oval), 'HDMI' (wide, two slanted lower corners), 'DisplayPort' (one slanted corner), "
        "'Network' (chunky, with a small clip), 'Sound' (thin round green pin).",
    "first-start-screens.svg": "Five small screens in reading order, numbered 1 to 5 (three on top, two below), each with a simple symbol and a short "
        "heading: '1 Language and country' (globe), '2 Keyboard' (keyboard), '3 Wi-Fi' (signal fan), '4 Account' (person), "
        "'5 PIN and privacy' (padlock). A line of text under them: 'The order can vary'.",
    "four-ways-to-stop.svg": "Four equal cards in a 2x2 grid, each with our own simple symbol, a heading and one short line: 'Sleep' (crescent) "
        "'Short break', 'Shut down' (power symbol) 'Finished for now', 'Restart' (circle arrow) 'Something odd', 'Hold the button' (finger on a "
        "button, with a red border) 'Only when frozen'.",
    "calm-checks.svg": "Seven numbered stepping stones in a winding path, each with a simple symbol and one or two words: '1 Power' (plug), "
        "'2 Cables' (connector), '3 Screen' (monitor), '4 Sound' (speaker), '5 Wait' (hourglass), '6 Hold the button' (power symbol), "
        "'7 Ask for help' (two people). The text sits beside each stone, not on the path.",
    "section-2": "Section picture, 480x340: a tidy desk by a window in a garden shed office, with a monitor, computer case, keyboard, mouse and "
        "speakers, cables neatly joined to the back of the case, and a glowing power button. Seed packets and a watering can sit on a separate shelf. "
        "No words needed.",
}

SIGN_IN = [("power_on", {}), ("unlock", {}), ("signin", {"pin": "2580"})]
DESK = {"lab": "bench", "pc": "desktop"}
DATA_IN = {"video": "hdmi", "keyboard": "usb1", "mouse": "usb2", "speakers": "audio", "network": "network"}
FROZEN_WARNING = ("Holding the power button throws away any work that was not saved. Use it only when a PC is frozen. "
                  "<strong>Never cut the power while the PC is updating</strong>, because this can stop Windows from starting.")


def plug(cable, port):
    return ("plug", {"cable": cable, "port": port})


FLIP_PSU, FLIP_WALL = ("flip", {"what": "psu"}), ("flip", {"what": "wall"})
PRESS_MONITOR, PRESS_PC = ("press", {"what": "monitor"}), ("press", {"what": "pc"})

L = [
    lesson("a-good-place-for-your-pc", "A Good Place for Your PC", "Choose a safe spot, sit comfortably and wipe a screen safely.",
        learn("Tess has a new PC", "<p>Tess runs Green Lane Community Garden and has bought her first computer. Where should it go?</p>"
              "<p>A computer gets warm while it works. It lets the heat out through <strong>vents</strong>, which are small slots or holes. "
              "If they are covered, the PC can get too hot.</p><!--term-->"
              + bullets("Put it on a hard, flat surface, such as a desk.", "Leave space around the vents.",
                        "Do not use it on a bed, sofa, cushion or carpet.", "Do not shut it inside a cupboard."),
              terms=[term("Vents", "Slots or holes that let warm air out of a computer.")]),
        learn("Water, sun and power", warn("Keep drinks away. A spill can damage the PC and can be dangerous with electricity. Have dry hands "
                                           "when you touch plugs. Never use a damaged cable, and never plug too many things into one socket.")
              + "<p>Pick a dry, airy room, out of direct sun and not too hot or cold. A <strong>surge protector</strong> is a good place to plug in. "
              "If a laptop comes in from the cold, let it warm up and dry before you switch it on.</p><!--term-->",
              terms=[term("Surge protector", "A block of sockets that helps to guard against sudden jumps in the electricity.")]),
        learn("Sit comfortably", "<p>A good seat saves aches later. Check these from the top down.</p>"
              + bullets("The screen is about an arm's length away.", "The top of the screen is level with your eyes.",
                        "Your shoulders are relaxed and your back is supported.", "The keyboard is a little below elbow height, and your wrists are straight.",
                        "Your feet are flat on the floor or a footrest.")
              + "<p>Take a short break often: 5 to 10 minutes away from the screen each hour.</p>",
              image=pic("safe-desk-2.svg", "A person sitting well at a computer desk, with the top of the screen just below eye level, straight wrists and flat feet.")),
        learn("A laptop needs care too", "<p>A laptop screen and keyboard are joined, so it is hard to get both at a good height. For long work, "
              "raise the laptop on a stand and add a separate keyboard and mouse.</p>"
              "<p>A hot laptop resting on your legs for a long time can burn your skin. A table is better for you and for the laptop, "
              "because air can move around it.</p>"),
        task("Your turn: a clean screen", warn("Always shut down and unplug before cleaning. Never spray liquid onto a computer.")
             + "<p>Tess's screen has fingerprints on it. Make it safe, clean all four marks, then get the PC working again.</p>"
             "<p>Use a soft <strong>microfibre cloth</strong>, the kind often used for glasses. Wipe gently in one direction. "
             "If a real mark will not shift, dampen the cloth very slightly with water. "
             "Do not use window cleaner or paper towels.</p>",
             {"lab": "clean", "item": "screen"},
             [("off", {}), ("unplug", {}), ("tool", {"id": "cloth"}), ("use", {"spot": 1}), ("use", {"spot": 2}), ("use", {"spot": 3}),
              ("use", {"spot": 4}), ("plug", {}), ("start", {})],
             [check("did", "The PC was turned off first", "Turn the PC off before anything touches the screen.", act="off"),
              check("did", "The PC was unplugged", "With the PC off, take its plug out.", act="unplug"),
              check("is", "The screen is clean, dry and working again", "Remove every mark, make sure nothing is wet, then plug in and turn on.",
                    what="done", is_=True)],
             ["Turn off the PC.", "Unplug it.", "Pick the dry microfibre cloth.", "Wipe the first mark.", "Wipe the second mark.",
              "Wipe the third mark.", "Wipe the fourth mark.", "Plug the PC in.", "Turn it on."],
             "Make it safe before you pick up a cloth."),
        quiz("Where is the best place for Tess's computer?",
             ["On a dry desk with space around its vents", "On a soft bed where it cannot fall very far", "Inside a closed cupboard to keep off dust", "On a sunny windowsill next to the plants"],
             "A hard, dry, flat surface with free space lets the warm air get away. Soft places and cupboards trap heat."),
        learn("What you know now", "<p>You can pick a safe home for a computer and look after your body while you use it.</p>",
              remember=["Hard, dry, flat, with space for air. No drinks nearby.", "Screen at arm's length, top just below eye level. Take short breaks.",
                        "Before cleaning: shut down and unplug."]),
    ),
    lesson("cables-and-ports", "Cables and Ports", "Match each plug to its socket, without forcing anything.",
        learn("What is a port?", "<p>A <strong>cable</strong> is a covered wire with a <strong>plug</strong> on the end. "
              "A <strong>port</strong> is the socket on the computer that the plug fits into. Each shape has its own job.</p>"
              "<!--term--><p>On a desktop PC, most ports are on the back of the case. A laptop has them along its sides.</p>",
              terms=[term("Port", "A socket on a computer where a cable or device plugs in.", "USB port")]),
        learn("Know the shapes", table(["Plug", "Looks like", "Used for"],
                    ["USB-A", "Flat rectangle, one way up", "Mouse, keyboard, memory stick"],
                    ["USB-C", "Small oval, either way up", "Many jobs, on newer devices"],
                    ["HDMI", "Wide, two slanted corners", "Picture and sound to a screen"],
                    ["DisplayPort", "Wide, one slanted corner", "Picture and sound to a screen"],
                    ["Network (Ethernet)", "Chunky, with a clip", "Internet by cable"])
              + "<p>If a plug will not go in, <strong>stop</strong>. Check the shape and turn it the right way round. Never force it.</p>",
              image=pic("plugs-side-by-side.svg", "Six computer plugs side by side: USB-A, USB-C, HDMI, DisplayPort, network and sound.")),
        learn("Sound and power", "<p>Round sound sockets are small. Where they have colours, <strong>lime green</strong> is for speakers or "
              "headphones, <strong>pink</strong> for a microphone and <strong>light blue</strong> for sound coming in. Many PCs have one shared "
              "headset socket, so look for the little symbols.</p>"
              "<p>A desktop power socket takes a lead with a three-pin end. Beside it there is often a switch marked <strong>I</strong> for on "
              "and <strong>O</strong> for off.</p>"),
        task("Your turn: find the ports", "<p>This is the back of a desktop PC. Click, or tap, each socket that the game asks for.</p>",
             {"lab": "point", "scene": "back", "find": ["powersocket", "usb", "hdmi", "network", "audio"]},
             [("tap", {"part": p}) for p in ["powersocket", "usb", "hdmi", "network", "audio"]],
             [check("is", "All five kinds of socket are found", "Read which socket is wanted, and compare the shapes with the table.", what="done", is_=True)],
             ["Click the power socket.", "Click the USB ports.", "Click the HDMI port.", "Click the network port.", "Click the audio sockets."],
             "HDMI has two cut corners. DisplayPort has only one."),
        task("Your turn: what is each cable for?", "<p>Ivan has emptied a box of cables onto the table. Put each one in the box that says what it does.</p>",
             {"lab": "match",
              "boxes": [{"id": "picture", "label": "Picture to a screen"}, {"id": "sound", "label": "Sound"},
                        {"id": "net", "label": "Internet by cable"}, {"id": "power", "label": "Power"}],
              "cards": [{"id": "hdmi", "label": "HDMI cable", "box": "picture", "why": "HDMI carries the picture, and sound with it, to a screen."},
                        {"id": "dp", "label": "DisplayPort cable", "box": "picture", "why": "DisplayPort joins a computer to a screen."},
                        {"id": "green", "label": "Speakers with a round green plug", "box": "sound", "why": "The lime green plug is for speakers or headphones."},
                        {"id": "ethernet", "label": "Network cable with a clip", "box": "net", "why": "The network cable joins the PC to the router for the internet."},
                        {"id": "lead", "label": "Three-pin power lead", "box": "power", "why": "This lead brings electricity to the PC."},
                        {"id": "charger", "label": "Laptop charger", "box": "power", "why": "The charger brings electricity to fill the battery."}]},
             [("put", {"card": c, "box": b}) for c, b in [("hdmi", "picture"), ("dp", "picture"), ("green", "sound"), ("ethernet", "net"),
                                                         ("lead", "power"), ("charger", "power")]],
             [check("is", "Every cable is with its job", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
             ["Put HDMI cable in Picture to a screen.", "Put DisplayPort cable in Picture to a screen.", "Put the green plug in Sound.",
              "Put the network cable in Internet by cable.", "Put the power lead in Power.", "Put the laptop charger in Power."],
             "Two cards go to the screen box and two to the power box."),
        learn("Two screen sockets?", "<p>Some desktop PCs have an extra part called a <strong>graphics card</strong>, which makes the picture. "
              "Then there can be screen ports in two places on the back.</p>"
              "<p>Plug the screen into the ports on the <strong>graphics card</strong>. On many tall PCs, these sit sideways, lower down. "
              "The upright ports higher up are often switched off.</p>"),
        quiz("A plug will not slide into a port. What should you do?",
             ["Stop and check its shape and way round", "Push much harder until it clicks into place", "Trim the plug a little so that it can fit", "Wiggle it firmly from side to side until in"],
             "A plug that fits goes in without a fight. Forcing it can bend pins and break the port."),
        learn("What you know now", "<p>You can tell the plugs apart, so the back of a PC is no longer a mystery.</p>",
              remember=["Each port has its own shape.", "Never force a plug.", "With a graphics card, plug the screen into the card."]),
    ),
    lesson("connect-a-desktop-pc", "Connect a Desktop PC", "Join up the cables in a safe order, then switch on.",
        learn("A safe order", warn("Use dry hands and undamaged cables. Do not overload a socket. Never open the computer case or the power supply.")
              + "<p>Set out the monitor and case where they will stay. Then work in this order, with the power <strong>off</strong>:</p>"
              + steps("Screen cable, from the monitor to the PC.", "Keyboard and mouse, into USB ports.", "Speakers and network cable, if you have them.",
                      "Power leads, <strong>last</strong>.")
              + "<p>Saving power until last means nothing is live while you fiddle.</p>"),
        learn("How the practice bench works", "<p>Below, you connect a pretend PC. Pick a cable from the list, then pick the port where it goes. "
              "A wrong port is refused and you are told why, so you can safely try.</p>"
              "<p>To take a cable out, pick it in the list again.</p>",
              win=DESK),
        task("Your turn: the cables first", "<p>Connect everything except the two power leads: the HDMI cable, keyboard, mouse, speakers and network cable.</p>",
             DESK, [plug(c, p) for c, p in DATA_IN.items()],
             [check("is", "The screen cable is in", "Find the wide port with two slanted corners for the HDMI cable.", what="plugged.video", is_="hdmi"),
              check("did", "The keyboard is connected", "The keyboard needs a flat rectangle port.", act="plug", args={"cable": "keyboard"}),
              check("did", "The mouse is connected", "The mouse needs a flat rectangle port too.", act="plug", args={"cable": "mouse"}),
              check("is", "The speakers are connected", "The speakers have a thin round plug.", what="plugged.speakers", is_="audio"),
              check("is", "The network cable is connected", "Look for the port that takes a chunky plug with a clip.", what="plugged.network", is_="network")],
             ["Put the HDMI cable in the HDMI port.", "Put the keyboard in a USB port.", "Put the mouse in another USB port.",
              "Put the speakers in the round green port.", "Put the network cable in the network port."],
             "Match the shape of each plug to the shape of a port."),
        learn("Power, then switches", "<p>Now the power leads go in: one to the PC and one to the monitor, each to the wall or surge protector. "
              "Then switch on in this order:</p>"
              + steps("The switch on the back of the PC, if it has one (<strong>I</strong> is on).", "The wall socket, if it has a switch.",
                      "The monitor button.", "The PC's power button.")
              + "<p>A small light usually shows that a device has power.</p>"),
        task("Your turn: bring it to life", "<p>The other cables are in. Add both power leads, then switch everything on until the desktop, "
             "the main screen with small pictures and a bar, shows.</p>",
             {"lab": "bench", "pc": "desktop", "plugged": DATA_IN},
             [plug("pcpower", "pcsocket"), plug("monitorpower", "monitorsocket"), FLIP_PSU, FLIP_WALL, PRESS_MONITOR, PRESS_PC],
             [check("is", "The PC has its power lead", "The thick three-pin lead goes into the socket on the PC.", what="plugged.pcpower", is_="pcsocket"),
              check("is", "The monitor has its power lead", "The monitor needs a power lead of its own.", what="plugged.monitorpower", is_="monitorsocket"),
              check("is", "The desktop is showing", "Check the switch on the back, the wall switch, the monitor button and the PC button.", what="ready", is_=True)],
             ["Plug in the PC power lead.", "Plug in the monitor power lead.", "Turn on the switch on the back.", "Turn on the wall switch.",
              "Press the monitor button.", "Press the PC power button."],
             "There are two leads, two switches and two buttons."),
        quiz("When you set up a desktop PC, which cables should go in last?",
             ["The power leads for the PC and the monitor", "The cables for the keyboard and for the mouse", "The screen cable from the monitor to the PC", "The speaker cable and also the network cable"],
             "With the power left until last, nothing is live while you connect the other parts."),
        learn("What you know now", "<p>You have connected a whole desktop PC. On a real one, look at each plug and port before you push.</p>",
              remember=["Power off while you connect. Power leads go in last.", "Monitor and PC each need power and their own button.",
                        "Never open the case or the power supply."]),
    ),
    lesson("connect-a-laptop", "Connect a Laptop", "Charge the battery, open the lid and switch on.",
        learn("Less to plug in", "<p>A laptop has its screen, keyboard and touchpad built in. It also has a <strong>battery</strong>, "
              "a store of power inside it, so it can work away from a socket.</p><!--term-->"
              "<p>Its <strong>charger</strong> fills the battery. It usually has a small block on the lead. One end goes into the laptop "
              "and the other into the wall. Plug in with dry hands. A mouse is optional.</p>",
              terms=[term("Battery", "A part that stores power so a device can work unplugged.")]),
        learn("Charger safety", warn("Do not use a charger or lead that is cracked, bare or burnt. Use the charger made for your laptop, or one its maker "
                                     "approves. If the battery or case looks swollen, stop using it and ask for help. Never try to open it.")
              + "<p>While charging or working, keep the laptop on a hard surface so the vents stay clear. Do not leave it charging on a bed "
              "or under a cushion.</p>"),
        learn("Opening, closing and starting", "<p>The <strong>lid</strong> is the half with the screen. Open it gently, holding the middle of "
              "its edge. Then press the power button.</p>"
              "<p>On many laptops, closing the lid does <strong>not</strong> turn it off. It goes to <strong>sleep</strong>, a low power rest. "
              "Open it again and you can usually carry on.</p>"
              "<p>A very flat battery may need to charge for at least 30 minutes before the laptop will start.</p>"),
        task("Your turn: start Tess's laptop", "<p>The battery is nearly empty. Connect the charger and the mouse, turn on the wall switch and start "
             "the laptop.</p>",
             {"lab": "bench", "pc": "laptop", "battery": 15},
             [plug("charger", "chargeport"), plug("mouse", "usb1"), FLIP_WALL, PRESS_PC],
             [check("is", "The charger is connected", "The charger's small round plug goes into the laptop.", what="plugged.charger", is_="chargeport"),
              check("is", "The wall socket is on", "A charger gives nothing while the wall switch is off.", what="on.wall", is_=True),
              check("is", "The laptop is on, with its mouse ready", "Connect the mouse to a USB port and press the power button.", what="ready", is_=True)],
             ["Plug in the charger.", "Plug the mouse into a USB port.", "Turn on the wall switch.", "Press the power button."],
             "Give it power first. The mouse goes in any USB port."),
        quiz("You close the lid of a laptop. On many laptops, what happens?",
             ["It goes to sleep and keeps your place", "It shuts down fully and closes your apps", "It restarts itself ready for next morning", "It empties the battery to protect the PC"],
             "Closing the lid often means sleep. Laptops can be set differently, so check what yours does."),
        learn("What you know now", "<p>You can get a laptop ready, whether it is on the desk or has been away from power for a while.</p>",
              remember=["The charger joins the laptop to the wall and fills the battery.", "Closing the lid often means sleep, not off.",
                        "Never use a damaged charger or a swollen battery."]),
    ),
    lesson("switch-on-and-sign-in", "Switch On and Sign In", "See what a first start asks, then sign in with a PIN.",
        learn("The first start", "<p>The first time a new PC starts, Windows asks some questions. This is called <strong>setup</strong>. "
              "The usual order is below, but it can vary.</p>"
              + steps("Language, country or region, and keyboard.", "The internet, usually by <strong>Wi-Fi</strong>.",
                      "Updates (fixes and improvements), then the <strong>licence terms</strong> (rules to read and accept).", "Sometimes a name for the PC.",
                      "Your account, then a PIN.", "Privacy choices and extra offers.")
              + "<p>A PC set up by a shop, school or family may skip all of this.</p><!--term-->",
              terms=[term("Wi-Fi", "A way to reach the internet without a cable, using radio signals.")],
              image=pic("first-start-screens.svg", "The usual first start screens in order: language and country, keyboard, Wi-Fi, account, then PIN and privacy.")),
        learn("Accounts and choices", "<p>An <strong>account</strong> is your own space on a PC or service. Windows 11 Home needs the internet "
              "to finish setup, and usually asks for a <strong>Microsoft account</strong>: an email address and a password.</p><!--term-->"
              "<p>Keep the password private. You may need to type a little here. If that is new, sit with someone you trust "
              "and do the typing yourself.</p>"
              "<p>Read each privacy choice and extra offer. Some offers cost money, and you can look for a way to say no.</p>",
              terms=[term("Account", "Your own name and password, which keep your things separate from other people's.")]),
        learn("Your PIN", "<p>A <strong>PIN</strong> is a short secret number that signs you in on one PC. You choose it during setup.</p><!--term-->"
              "<p>The practice PIN here is <strong>2580</strong>. A real PIN must be harder to guess, so avoid patterns, "
              "birthdays and <strong>1234</strong>. Tell nobody.</p>"
              "<p>If you forget it and use a Microsoft account, look for <strong>I forgot my PIN</strong> under the PIN box.</p>",
              terms=[term("PIN", "A secret number that signs you in on one PC.")]),
        task("First, type some numbers", "<p>Before signing in, practise the number keys. They are in a row near the top of the keyboard. "
             "<strong>Enter</strong> is a large key to the right of the letters. It tells the PC you have finished.</p>"
             "<p>Click the typing box, type each number, then press Enter. If you make a mistake, the <strong>Backspace</strong> key rubs it out. "
             "The drawn keyboard shows where to find each key.</p>",
             {"lab": "keys", "lines": ["2580", "1937"], "keyboard": True},
             [("type", {"text": "2580"}), ("enter", {}), ("type", {"text": "1937"}), ("enter", {})],
             [check("is", "Both numbers are typed and entered", "Type the number on the screen, then press Enter. Do this for both lines.", what="done", is_=True)],
             ["Type 2580.", "Press Enter.", "Type 1937.", "Press Enter."], "Watch which key lights up on the drawn keyboard."),
        learn("Try it: three steps to get in", "<p>This practice PC is off. It is already set up, so it asks only for the PIN.</p>"
              + steps("Press the <strong>Power</strong> button.", "Click the <strong>lock screen</strong>, the picture with the time.",
                      "Type <strong>2580</strong>. If nothing happens, press Enter.")
              + "<p>A wrong PIN here does no harm.</p>",
              win={"power": "off"}),
        task("Your turn: sign in for Tess", "<p>Tess wants to see the desktop, the main screen you reach after signing in. Start the PC and sign in.</p>",
             {"power": "off"}, SIGN_IN,
             [check("is", "Tess is signed in and the desktop shows", "Switch on, get past the picture with the time, then enter the PIN.", what="power", is_="on")],
             ["Press the Power button.", "Click the lock screen.", "Type 2580.", "Press Enter if the desktop has not appeared."],
             "The PIN is 2580."),
        quiz("Which of these is the best idea for a real PIN?",
             ["A number that is hard to guess and kept private", "The year you were born, so that it is not forgotten", "The numbers 1234, which are very quick to type", "A number written on a note stuck to the screen"],
             "A PIN protects your files. Others can guess birthdays and simple patterns, and anyone can read a note."),
        learn("What you know now", "<p>You know what a first start may ask, and you can sign in.</p>",
              remember=["Setup asks about language, internet, account and PIN. The order can vary.", "A PIN is secret and hard to guess.",
                        "Power button, lock screen, PIN, desktop."]),
    ),
    lesson("switch-off-the-right-way", "Switch Off the Right Way", "Choose sleep, restart or shut down, and know what to do if the PC freezes.",
        learn("Three good ways to stop", "<p>On the practice PC, the <strong>Start</strong> button is the four round dots at the bottom. "
              "Click it, then click the <strong>Power</strong> symbol in the panel that opens.</p>"
              + table(["Choice", "What happens", "Use it when"],
                      ["Sleep", "Rests on little power and keeps your place", "You will be back soon"],
                      ["Shut down", "Closes things and turns off", "You have finished"],
                      ["Restart", "Turns off, then starts again", "Something is behaving oddly"])
              + "<p><strong>Save</strong> your work first, which means storing it as a file so it is kept. Section 5 shows how.</p>",
              image=pic("four-ways-to-stop.svg", "Four ways to stop: sleep for a short break, shut down when finished, restart for odd behaviour and hold the button only when frozen.")),
        learn("Why not pull the plug?", warn("Do not switch off at the wall or pull the lead while a PC is running. You can lose work and damage files.")
              + "<p>Shut down first, and wait until the screen and lights go off. The exception is danger, such as smoke or a spill, if you can reach the switch safely.</p>"
              "<p>Pressing the power button or closing a laptop lid often means <strong>sleep</strong>, so use the Start menu when you want "
              "to shut down.</p>"),
        learn("Try it: sleep and wake", "<p>Explore as much as you like. This pretend PC cannot harm your own computer, and nothing here can be lost for good.</p>"
              + steps("Click <strong>Start</strong>, then <strong>Power</strong>, then <strong>Sleep</strong>.", "Click the dark screen to wake the PC.",
                      "Click the lock screen and type <strong>2580</strong>."),
              win={}),
        task("Your turn: finished for the day", "<p>Tess has finished at the computer and is going home. Turn the PC off properly.</p>",
             {}, [("shutdown", {})],
             [check("is", "The PC is shut down", "Choose the option that turns the PC off, not the one that rests it.", what="power", is_="off")],
             ["Click Start.", "Click Power.", "Click Shut down."], "The choices are inside the Start menu."),
        task("Your turn: behaving oddly", "<p>The PC has started to behave strangely. Give it a fresh start, then sign in again.</p>",
             {}, [("restart", {}), ("unlock", {}), ("signin", {"pin": "2580"})],
             [check("did", "The PC has restarted", "Pick the choice that turns the PC off and on again by itself.", act="restart"),
              check("is", "You are signed in again", "After the restart, open the lock screen and enter 2580.", what="power", is_="on", given=True)],
             ["Click Start.", "Click Power.", "Click Restart.", "Click the lock screen.", "Type 2580."],
             "One choice closes everything and then starts again."),
        learn("If the PC is frozen", warn(FROZEN_WARNING)
              + "<p><strong>Frozen</strong> means nothing answers: the pointer or the screen is stuck. First, wait a minute. It may catch up.</p>"
              "<p>If it is still stuck, press and <strong>hold</strong> the power button until the PC turns off. This is usually 5 to 10 seconds, "
              "but it differs between makes. Then wait a moment and press it once to start.</p>"),
        fill("Choose the right word for each gap.",
             ["For a short break, choose [[Sleep]].", "When you have finished, choose [[Shut down]].", "If the PC behaves oddly, choose [[Restart]]."],
             ["Hold", "Unplug"], "Sleep keeps your place, shut down turns the PC off and restart gives it a fresh start."),
        quiz("The PC is showing a message that it is installing updates. What should you do?",
             ["Leave the power on and wait for it", "Hold the power button until it is dark", "Switch it off at the wall straight away", "Pull out the lead and then plug it in"],
             "Cutting the power during an update can stop Windows from starting. Updates can take a while, so wait."),
        learn("What you know now", "<p>You can leave a PC safely, whatever the reason.</p>",
              remember=["Sleep for a break, shut down when done, restart for odd behaviour.", "Never cut the power during an update.",
                        "Frozen: wait first, then hold the power button."]),
    ),
    lesson("pc-something-went-wrong", "Something Went Wrong?", "A calm order of checks for a dark screen, no sound, a frozen PC or a flat laptop.",
        learn("Stay calm and check in order", warn("If you smell burning or see smoke or sparks, stop. Get away and call for help. "
                                                   "After a spill, switch off at the wall only if it is dry and safe there. Never open the case or power supply.")
              + steps("<strong>Power:</strong> sockets, switches and lights.", "<strong>Cables:</strong> with dry hands, check they are fully in and not damaged.",
                      "<strong>Screen:</strong> on, with the right input.", "<strong>Sound:</strong> volume up, speakers on.",
                      "<strong>Wait</strong> a few minutes.", "<strong>Hold the power button</strong>, only if frozen. Unsaved work is lost. Never during an update.", "<strong>Ask for help.</strong>")
              + "<p>Change one thing at a time, then look again.</p>",
              image=pic("calm-checks.svg", "Seven checks in order: power, cables, screen, sound, wait, hold the power button, ask for help.")),
        task("Fault 1: the screen is black", "<p>Tess says: \"The screen is black, and the PC shows no light!\" Start with the first check, power. "
             "Find the cause and get the desktop back.</p><p>On a real PC, check the power leads and the switch on the back too. "
             "If only the screen is dark, check the monitor's own power button.</p>",
             {**DESK, "fault": "wall"}, [FLIP_WALL, PRESS_PC],
             [check("is", "Electricity is reaching the PC again", "Look at the wall socket and its switch.", what="on.wall", is_=True),
              check("is", "The desktop is back", "Once there is power, the PC still needs its own button pressed.", what="ready", is_=True)],
             ["Turn on the wall switch.", "Press the PC power button."], "Is the wall switch on?"),
        task("Fault 2: \"No signal\"", "<p>The monitor is on but says <strong>No signal</strong>. That means no picture is reaching it. "
             "Check the cable from the PC.</p><p>On a real PC, also check that the monitor's <strong>Input</strong> or <strong>Source</strong> "
             "button is set to the socket you used.</p>",
             {**DESK, "fault": "video"}, [plug("video", "hdmi")],
             [check("is", "The picture is back", "One cable between the PC and the screen is loose. Connect it.", what="ready", is_=True)],
             ["Plug the HDMI cable into the HDMI port."], "Look at the list of cables. Which one is not in?"),
        task("Fault 3: no sound", "<p>Ivan plays a video about beans, but hears nothing. Get some sound.</p>"
             "<p>On a real PC, check that the speakers are plugged in and switched on, that the sound is not <strong>muted</strong> (silenced), "
             "and that headphones are unplugged. Then try a restart.</p>",
             {**DESK, "fault": "sound"}, [("volume", {"to": 50})],
             [check("is", "The PC is making sound", "The speakers are connected, so check how loud the PC is set to be.", what="sound", is_=True)],
             ["Press Louder."], "Look at the volume number under the picture."),
        learn("Waiting, then holding", warn(FROZEN_WARNING)
              + "<p>A black screen can be an update at work. Wait at least 5 minutes, and longer if it says it is updating.</p>"
              "<p>A frozen PC ignores the mouse and keyboard. Give it a minute. If nothing changes, hold the power button until it turns off, "
              "usually 5 to 10 seconds. Then press it once.</p>"),
        task("Fault 4: the PC is frozen", warn("Unsaved work will be lost. Never do this during an update.")
             + "<p>You have waited, and this PC still will not answer. It is not updating. Turn it off the last-resort way, then start it again. "
             "On the practice bench there is a button called <strong>Hold the power button</strong>.</p>",
             {**DESK, "fault": "frozen"}, [("hold", {}), PRESS_PC],
             [check("did", "The frozen PC was turned off with the power button", "Use the long hold on the power button, not the wall switch.", act="hold"),
              check("is", "The PC is working again", "When it is off, press the power button once.", what="ready", is_=True)],
             ["Hold the power button.", "Press the power button once."], "A short press does nothing on a frozen PC."),
        task("Fault 5: the flat laptop", "<p>Tess left the laptop unplugged all weekend and now it will not start. Bring it back. "
             "The practice bench speeds up time, but a real flat battery may need at least 30 minutes.</p>",
             {"lab": "bench", "pc": "laptop", "fault": "battery"}, [plug("charger", "chargeport"), ("wait", {}), PRESS_PC],
             [check("is", "The charger is connected", "A flat battery needs the charger.", what="plugged.charger", is_="chargeport"),
              check("is", "The laptop is working again", "Let the battery charge for a while, then press the power button.", what="ready", is_=True)],
             ["Plug in the charger.", "Press Wait a few minutes.", "Press the power button."], "Power first, then patience."),
        quiz("A desktop PC will not start and shows no lights. What should you check first?",
             ["That it has power at the socket and switches", "That the speakers are turned up loud enough", "That the monitor shows the correct input", "That the network cable is pushed right in"],
             "With no lights at all, start with power: the lead, the wall switch and the switch on the back."),
        learn("What you know now", "<p>Many scary problems have small causes. If your checks do not help, asking someone is the right step. "
              "Tell them what you saw and what you have tried.</p>",
              remember=["Power, cables, screen, sound, wait, hold the button, ask.", "Never open the case or power supply.",
                        "Never cut the power during an update."]),
    ),
    lesson("computer-section-2-quiz-and-project", "Section 2 Quiz and Project", "Check what you know, then set up a PC on your own.",
        quiz("Why should the vents of a computer be left uncovered?",
             ["So that warm air can get out of it", "So that the sound can be much louder", "So that the Wi-Fi signal can get in", "So that the battery can fill by itself"],
             "Computers make heat. Covered vents trap it, and a hot computer can slow down, switch off or be damaged."),
        quiz("Which plug is wide and has two slanted lower corners?",
             ["HDMI, for picture and sound", "USB-A, for a mouse or keyboard", "Ethernet, for a network cable", "USB-C, the small oval one"],
             "HDMI carries picture and sound to a screen. DisplayPort looks similar but has one slanted corner."),
        quiz("How should you clean a computer screen?",
             ["Shut down, unplug and wipe with a soft cloth", "Leave it on and spray window cleaner over it", "Shut down and scrub it with a dry paper towel", "Leave it on and use a vacuum cleaner on it"],
             "Make it safe first, then wipe gently with a microfibre cloth that is dry or only slightly damp."),
        quiz("You are stopping for a short break and want to carry on quickly. What do you choose?",
             ["Sleep", "Shut down", "Restart", "Unplug"], "Sleep uses little power and keeps your place."),
        quiz("A PC has been frozen for a while and is not updating. What is the last-resort step?",
             ["Hold the power button until it turns off", "Press the monitor button several times over", "Open the case and check the parts inside", "Pull the keyboard out and put it back in"],
             "Holding the power button forces the PC off. Unsaved work is lost, so wait first."),
        task("Project: the garden office PC", warn("Dry hands, undamaged cables, and never open the case.")
             + "<p>Set up the PC in Tess's new office from nothing.</p>"
             + steps("Connect all the cables, leaving power until last.", "Switch everything on and see the desktop."),
             DESK,
             [plug(c, p) for c, p in DATA_IN.items()] + [plug("pcpower", "pcsocket"), plug("monitorpower", "monitorsocket"),
                                                          FLIP_PSU, FLIP_WALL, PRESS_MONITOR, PRESS_PC],
             [check("is", "The screen is connected to the PC", "Connect the HDMI cable.", what="plugged.video", is_="hdmi"),
              check("did", "The keyboard is connected", "Give the keyboard a USB port.", act="plug", args={"cable": "keyboard"}),
              check("did", "The mouse is connected", "Give the mouse a USB port.", act="plug", args={"cable": "mouse"}),
              check("is", "The speakers are connected", "The speakers use the round green port.", what="plugged.speakers", is_="audio"),
              check("is", "The network cable is connected", "Find the port for the plug with a clip.", what="plugged.network", is_="network"),
              check("is", "The PC has power connected", "The PC needs its three-pin lead.", what="plugged.pcpower", is_="pcsocket"),
              check("is", "The monitor has power connected", "The monitor needs its own lead.", what="plugged.monitorpower", is_="monitorsocket"),
              check("is", "The switch on the back is on", "Check the switch beside the PC's power socket.", what="on.psu", is_=True),
              check("is", "The monitor is on", "The screen has its own button.", what="on.monitor", is_=True),
              check("is", "The desktop is showing", "With the power on everywhere, press the PC's own button.", what="screen", is_="desktop")],
             ["Connect the HDMI cable, keyboard, mouse, speakers and network cable.", "Plug in both power leads.",
              "Turn on the switch on the back and the wall switch.", "Press the monitor button.", "Press the PC power button."],
             "Cables, power, switches, then buttons.", project=True),
        task("Project: Tess's first evening", "<p>The new PC is ready, and Tess wants to see it work. Start it, sign in with the practice PIN, <strong>2580</strong>, and then turn it off the right way for the night.</p>",
             {"power": "off"}, [("power_on", {}), ("unlock", {}), ("signin", {"pin": "2580"}), ("shutdown", {})],
             [check("did", "You signed in", "Press Power, click the lock screen, then type the PIN.", act="signin"),
              check("did", "You shut the PC down properly", "Click Start, then Power, then Shut down.", act="shutdown")],
             ["Press the Power button.", "Click the lock screen.", "Type 2580.", "Click Start, then Power.", "Click Shut down."],
             "There are three steps to get in. The way out is in the Start menu.", project=True),
        learn("What you know now", "<p>You can set up a computer, start it, stop it and deal with common trouble. Well done. Tess is ready to begin.</p>"
              "<p>Want more? Later, the <a href=\"../windows-course/index.html\">Windows 11 course</a> goes further with signing in and power choices.</p>",
              remember=["Safe place, correct ports, power last.", "Stop the right way: sleep, restart or shut down.",
                        "When something fails, check calmly and in order."]),
    ),
]

if __name__ == "__main__":
    write(2, L)
