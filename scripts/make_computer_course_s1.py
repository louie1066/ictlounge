"""Computer Basics (Beginner), Section 1: What Is a Computer? See computer_course_lib.py."""
from computer_course_lib import *

# The diagrams of this section: file name in images/computer-course/ -> drawing brief. Own drawings only, 640x480,
# text 20px or more, no real logos. "section-1" is the 480x340 section picture.
PICTURES = {
    "section-1": "A friendly desk in a garden shed office: an open laptop, a phone and a tablet beside a potted plant and a small watering can. A window shows garden beds outside. No words.",
    "desktop-computers.svg": "Two panels side by side, labelled Desktop and All-in-one.",
    "laptop.svg": "One open laptop, labelled Laptop.",
    "tablet-and-phone.svg": "Two panels side by side, labelled Tablet and Phone.",
    "hidden-computers.svg": "Four equal cards in a 2x2 grid, each with a simple drawing and a label: 'Washing machine', 'Microwave', 'Car' and 'Watering timer' (a timer on a garden tap with a hose). "
        "In each drawing a small glowing chip symbol sits near the control panel or dashboard. Title at the top: 'A computer hides inside'.",
    "kitchen-comparison.svg": "One kitchen scene in three clear areas, no arrows. A cook following a recipe card, labelled 'Cook = processor'. A worktop in front of the cook with a few ingredients and a bowl, "
        "labelled 'Worktop = memory'. A large closed cupboard with one door open showing full shelves, labelled 'Cupboard = storage'. Labels sit in empty space, never on lines.",
    "input-process-output.svg": "Three equal boxes in a row joined by two arrows in the gaps between them: 'Input' (a keyboard), 'Processing' (a processor chip), 'Output' (a screen). "
        "A fourth box, 'Storage' (a drive), sits under the middle box, joined to it by a two-headed arrow in the gap. No arrow crosses a box or a word.",
}

# Real photos: file name in images/computer-course/ -> file in content/image-library (scaled to 640 wide). Credits are in library.json.
PHOTOS = {
    "computer-part-motherboard.jpg": "motherboard-1.jpg",
    "computer-part-processor.jpg": "cpu-1.jpg",
    "computer-part-memory.jpg": ("ram-3.jpg", (.06, .03, .22, .97), 90),   # one module, cut out and turned flat
    "computer-part-storage-drives.jpg": "ssd-and-hard-disk-1.jpg",
}


def point_task(title, html_text, scene, find, solution, hint):
    """A task: find the named parts of a drawing, in order."""
    return task(title, html_text, {"lab": "point", "scene": scene, "find": find}, [("tap", {"part": p}) for p in find],
                [check("is", "Every part that was asked for is found", "Read the name above the drawing, then choose that part. A wrong choice tells you what you picked.", what="done", is_=True)],
                solution, hint)


def match_task(title, html_text, boxes, cards, solution, hint, **more):
    """A task: put every card in its box. boxes: (id, label). cards: (id, label, box, why it does not go elsewhere)."""
    return task(title, html_text,
                {"lab": "match", "boxes": [{"id": i, "label": t} for i, t in boxes],
                 "cards": [{"id": i, "label": t, "box": b, "why": w} for i, t, b, w in cards]},
                [("put", {"card": c[0], "box": c[2]}) for c in cards],
                [check("is", "Every card is in the right box", "Some cards are still waiting. Choose a card, then choose its box.", what="done", is_=True)],
                solution, hint, **more)


L = [
    lesson("what-computers-are-for", "What Is a Computer For?", "Learn how to use this page, try your mouse, and find out what a computer does.",
        learn("How to use this page",
              "<p>Start here. You cannot break anything on this page.</p>"
              "<!--term--><p>To scroll, turn the small wheel on your mouse, or slide two fingers on a touchpad (the flat square below a laptop keyboard). On a touch screen, slide one finger up.</p>"
              "<p>A <strong>mouse</strong> moves a little arrow on the screen, called the <strong>pointer</strong>. On a touch screen, you tap with your finger instead of clicking.</p><!--term-->"
              "<p>When you have read a step, click <strong>Continue</strong> at the bottom.</p>",
              terms=[term("Scroll", "Move the page up or down to see more of it."),
                     term("Click", "Put the pointer on something and press the left mouse button once.")]),
        task("Try it: move and click",
             "<p>Practise in the garden below. First move the pointer onto each thing. Then click each watering can. On a phone or tablet, tap each one with your finger instead.</p>"
             "<p>When both games are finished, click <strong>Submit</strong> under them to have your work checked. Then click <strong>Continue</strong>.</p>",
             {"lab": "mouse", "drills": ["move", "click"]}, [("finish", {"drill": "move"}), ("finish", {"drill": "click"})],
             [check("is", "Both mouse games are finished", "Finish the two games in the garden. The words above them say what to do.", what="done", is_=True)],
             ["Move the pointer onto each thing and rest there, or tap it.", "Click or tap each watering can once.", "Click or tap Submit."],
             "Slide the mouse slowly on the table. Press the left button once, then let go."),
        learn("Meet Tess",
              "<p>In this course you help <strong>Tess</strong>. Tess has just bought her first computer, to help run <strong>Green Lane Community Garden</strong>.</p>"
              "<p>Tess wants to write lists of seeds, send messages to helpers and look up why the bean leaves have holes. But she has never used a computer before.</p>"
              "<p><strong>Ivan</strong>, a friend who also gardens there, has used one for years. Together you will answer her questions, one small step at a time.</p>"),
        learn("So what is a computer?",
              "<!--term-->"
              "<p><strong>Information</strong> can be words, numbers, pictures or sounds. A computer takes it in, works on it, shows you a result and can keep it for later.</p>"
              "<!--term--><p>The computer does not think like a person. It does what its programs tell it to do, very fast.</p>",
              terms=[term("Computer", "A machine that follows instructions to work with information."),
                     term("Program", "A list of instructions for a computer.", "A calculator program")],
              remember=["A computer follows instructions to work with information."]),
        learn("What can Tess do with it?",
              "<p>One computer can do many different jobs, because it can run many different programs. At the garden, Tess could use it to:</p>"
              + bullets("write a sign for the gate", "add up the money from the plant sale", "keep photos of the pumpkins", "send a message to a helper", "find out when to sow carrots", "see and talk to someone far away on a video call")
              + "<p>A watering can does one job. A computer changes its job when you open a different program.</p>"),
        quiz("Ivan asks what makes a computer different from a watering can. What is the best answer?",
             ["It follows programs, so it can do many different jobs", "It runs on electricity, so it can think like a person", "It has a screen, so it can only be used for reading", "It costs more money, so it never makes any mistakes"],
             "Programs are lists of instructions. Change the program and the same machine does a new job. A computer does not think as people do, and mistakes can happen."),
        fill("Complete what Ivan tells Tess.",
             ["A computer follows [[instructions]] to work with [[information]].",
              "A list of instructions for a computer is called a [[program]]."],
             ["electricity", "furniture", "weather"],
             "Instructions, information and program are three words you will meet again and again."),
        learn("Worries are normal",
              "<p>Many people feel nervous the first time. Tess does too. Nothing you do on this page can change your own files or harm your computer.</p>"
              + wrong("<strong>\"I clicked the wrong thing.\"</strong> That is fine. Read the message, then try again.",
                      "<strong>\"The page will not go any further.\"</strong> A question or task on the step may still need an answer. Finish it, then click Continue.",
                      "<strong>\"I cannot see the button.\"</strong> Scroll down. It may be lower on the page.",
                      "<strong>\"I want to read that again.\"</strong> Click <strong>Back</strong>.")),
        learn("What you know now",
              "<p>You can move around this page and click things. You also know what a computer is. Next, you will meet the different shapes that computers come in.</p>",
              remember=["Scroll to see more. Click Continue to move on.", "A computer follows instructions to work with information.", "Different programs let one computer do different jobs."]),
    ),

    lesson("kinds-of-computer", "Kinds of Computer", "Tell desktops, laptops, tablets and phones apart, and spot computers hiding in everyday things.",
        learn("The desktop computer",
              "<p>You will often see the letters <strong>PC</strong>. They stand for <strong>personal computer</strong>: a computer made for one person to use at a time.</p>"
              "<!--term--><p>A desktop usually has a box called the case, with a separate screen, keyboard and mouse.</p>"
              "<p>An <strong>all-in-one</strong> is a desktop with the working parts built in behind the screen, so there is no separate box.</p>",
              image=pic("desktop-computers.svg", "A desktop computer with a separate case, next to an all-in-one computer.", h=248),
              terms=[term("Desktop computer", "A computer that stays in one place and plugs into the wall.")]),
        learn("The laptop",
              "<!--term--><p>The screen is in the lid. The keyboard and a touchpad are in the bottom half.</p>"
              "<p>A laptop has a <strong>battery</strong>, which stores electricity. That means you can use it for a while without a plug. When the battery runs low, you connect the charger.</p>"
              "<p>Tess likes the idea of carrying a laptop from the shed to a garden bench.</p>",
              image=pic("laptop.svg", "An open laptop with its screen, keyboard and touchpad.", h=360),
              terms=[term("Laptop", "A computer that folds shut like a book, so you can carry it.")]),
        learn("Tablets and phones",
              "<!--term--><p>You use a tablet by touching the glass. Some tablets can have a keyboard added.</p>"
              "<p>A <strong>smartphone</strong>, usually called a phone, is a small computer that fits in a pocket and can also make calls.</p>"
              "<p>So if you use a smartphone, you have used a computer already. Some ideas in this course will feel familiar.</p>"
              "<p>Very large computers called <strong>servers</strong> store websites and send them to other computers.</p>",
              image=pic("tablet-and-phone.svg", "A tablet next to a smartphone.", h=248),
              terms=[term("Tablet", "A flat computer that is mostly screen.")]),
        match_task("Help Tess sort them out",
                   "<p>Put each description in the right box. Choose a card first, then choose its box.</p>",
                   [("desktop", "Desktop"), ("laptop", "Laptop"), ("small", "Tablet or phone")],
                   [("wall", "Separate case and screen", "desktop", "A separate case and screen belong to a desktop."),
                    ("stays", "Stays on one desk, plugged in", "desktop", "A computer that stays plugged in on one desk is a desktop."),
                    ("fold", "Folds shut, keyboard built in", "laptop", "Folding shut with a built-in keyboard describes a laptop."),
                    ("pad", "Has a lid and a touchpad", "laptop", "A lid and a touchpad are found on a laptop."),
                    ("pocket", "Fits in a pocket and makes calls", "small", "Only the phone fits in a pocket."),
                    ("flat", "A flat slab you mostly touch", "small", "A flat touch screen is a tablet or a phone.")],
                   ["Put the two cards about staying in one place or having a separate case in Desktop.", "Put the folding card and the touchpad card in Laptop.", "Put the pocket card and the flat card in Tablet or phone."],
                   "Ask yourself: can it fold? Can it fit in a pocket? Does it stay on a desk?"),
        learn("Hidden computers",
              "<p>Some computers do not look like computers at all. A small one is built into a machine to do one job. It may have no keyboard and only a tiny screen, or none.</p>"
              "<p>You can find them in washing machines, microwaves, cars and televisions. The timer that waters the garden at night may hold one too.</p>"
              "<p>When you choose a wash, you are giving a hidden computer an instruction.</p>",
              image=pic("hidden-computers.svg", "A washing machine, a microwave, a car and a garden watering timer, each with a small computer chip inside.")),
        quiz("Tess wants one computer to carry round the garden and type long lists on. Which suits this best?",
             ["A laptop, as it has a keyboard and a battery", "A desktop, as it stays plugged in on one desk", "A server, as it sends websites to many people", "A car computer, as it is built in to do one job"],
             "A laptop can be carried, runs on its battery and has a keyboard for long lists. A tablet with an added keyboard could also do the job."),
        learn("Easy to mix up",
              "<p>These catch many people out. Ivan was once confused by the first one.</p>"
              + wrong("<strong>\"The screen is the computer.\"</strong> On a desktop with a separate case, the screen only shows things. The working parts are in the case.",
                      "<strong>\"My all-in-one has no case, so where is the computer?\"</strong> It is behind the screen.",
                      "<strong>\"A phone is not a real computer.\"</strong> It is one. It follows instructions and works with information.",
                      "<strong>\"PC means any computer.\"</strong> People usually use it for a desktop or laptop, often one that runs Windows.", title="Common mix-ups")),
        learn("What you know now",
              "<p>You can name the main kinds of computer. This course uses a Windows PC, which may be a desktop or a laptop. Next, you will find the parts you can see.</p>",
              remember=["Desktop: stays put. Laptop: folds and has a battery.", "Tablets and phones are computers you touch.", "Many everyday machines have a small computer inside."]),
    ),

    lesson("parts-you-can-see", "Parts You Can See", "Name the parts of a desktop computer and a laptop.",
        learn("Explore a desk",
              "<p>Here is a desktop computer and the things plugged into it or working with it. Choose any part of the drawing to find out its name and its job.</p>"
              "<p>Take your time. Try all of them. There are no wrong answers here.</p>"
              "<!--term-->",
              terms=[term("Device", "A thing you connect to a computer.", "A mouse or a printer")],
              win={"lab": "point", "scene": "desk", "explore": True}),
        learn("The case and the monitor",
              "<!--term--><!--term-->"
              "<p>The monitor and the case usually each have their own power button. Turning the monitor off makes the picture go away, but the computer in the case can still be running.</p>"
              "<p>The <strong>keyboard</strong> is for typing. The <strong>mouse</strong> moves the pointer. <strong>Speakers</strong> play sound. A <strong>webcam</strong> is a camera for video calls.</p>"
              + wrong("<strong>\"I turned the computer off, but it is still humming.\"</strong> You may have turned off only the monitor."),
              terms=[term("Monitor", "The screen of a desktop computer."),
                     term("Case", "The box that holds the parts that do the work. A tall one is also called a tower.")]),
        point_task("Your turn: find the parts on the desk",
                   "<p>Tess asks, \"Which one is which?\" Find each part that is named above the drawing.</p>",
                   "desk", ["case", "monitor", "keyboard", "mouse", "speakers", "webcam", "printer"],
                   ["Choose the tall box.", "Choose the screen.", "Choose the board with keys.", "Choose the mouse.", "Choose a speaker.", "Choose the small camera.", "Choose the printer."],
                   "The case is the tall box. The monitor is the screen."),
        learn("Explore a laptop",
              "<p>A laptop has most of those parts built into one folding body. Choose the parts of this one to see what each does.</p>"
              "<!--term--><p>You can plug in things such as a mouse or a memory stick (a small device for carrying files).</p>"
              "<p>You may add a separate mouse to a laptop if you find the touchpad hard to use.</p>",
              win={"lab": "point", "scene": "laptop", "explore": True},
              terms=[term("USB port", "A small socket, often in the side of a laptop, for adding devices.")]),
        point_task("Your turn: find the parts of a laptop",
                   "<p>Now find each named part on the laptop.</p>",
                   "laptop", ["screen", "keyboard", "touchpad", "powerbutton", "camera", "usb", "charger"],
                   ["Choose the screen.", "Choose the keys.", "Choose the flat square below the keys.", "Choose the power button.", "Choose the camera above the screen.", "Choose the USB port on the side.", "Choose the charger."],
                   "The camera is at the top of the lid. The touchpad is below the keys."),
        quiz("The screen of Tess's desktop computer is dark, but the case is humming. What is the best first thing to check?",
             ["That the monitor itself is switched on", "That the printer itself has some paper", "That the speakers are turned up loud", "That the mouse is near the keyboard"],
             "The monitor has its own power. A working case with a dark screen often means that the monitor is off, or not properly connected."),
        learn("Your PC may differ",
              "<p>Makers put buttons and sockets in different places. Look for the shapes and symbols, not the exact spot.</p>"
              + wrong("<strong>\"I have no webcam or speakers.\"</strong> On many laptops and all-in-ones they are built in, so you may only see tiny holes or a small lens.",
                      "<strong>\"The router is my computer.\"</strong> A <strong>router</strong> is a separate box that shares the internet around your home.",
                      "<strong>\"Without Wi-Fi I can never go online.\"</strong> <strong>Wi-Fi</strong> is a link to the router without a wire. Many computers can use a network cable instead.", title="Easy to mix up")),
        learn("What you know now",
              "<p>You can point to the parts of a desktop and a laptop and say what they do. Next, you will peek inside the case, using a drawing.</p>",
              remember=["The monitor shows the picture. The case does the work.", "A laptop has its screen, keyboard and touchpad built in.", "A USB port is a socket for adding devices."]),
    ),

    lesson("parts-inside", "Parts Inside", "Meet the processor, memory and storage, the three parts that matter most to you.",
        learn("Look inside, safely",
              warn("Do not open a computer case or a laptop to look. There is electricity inside that can hurt you, and parts that are easy to damage. A drawing shows you all you need.")
              + "<p>This drawing is a desktop case with its side taken off. Choose each part to learn its name. A laptop has much the same kinds of part, packed into a smaller space.</p>",
              win={"lab": "point", "scene": "inside", "explore": True}),
        learn("The main board and helpers",
              "<!--term-->"
              "<p>Three helpers work beside it:</p>"
              + bullets("The <strong>power supply</strong> takes electricity from the wall and changes it to the low voltages (strengths) that the parts need.",
                        "A <strong>fan</strong> moves heat away. Some thin laptops have no fan.",
                        "The <strong>graphics</strong> part makes the picture for the screen. It may be built into the processor or be a separate card."),
              image=pic("computer-part-motherboard.jpg", "A blue motherboard with a white processor socket and coloured slots.", 640, 370),
              terms=[term("Motherboard", "The large flat board that joins the parts, so they can pass information to each other.")]),
        learn("The processor",
              "<!--term--><p>The processor is also called the CPU, short for central processing unit.</p>"
              "<p>It is a small flat chip. A <strong>chip</strong> is a tiny set of electronic circuits.</p>"
              "<p>When Tess adds up the plant sale money, the processor does the sum. It sits on the motherboard, usually under something that carries its heat away.</p>",
              image=pic("computer-part-processor.jpg", "The front and back of a computer processor: a flat square chip with a metal top and many small contacts underneath.", 640, 540),
              terms=[term("Processor", "The part that follows the instructions in your programs and does the working out.")]),
        learn("Memory",
              "<!--term-->"
              "<p>It is very fast, but it is emptied when the power goes off. That is why you <strong>save</strong> your work, which means keeping a copy that stays.</p>"
              "<p>Size is measured in <strong>gigabytes (GB)</strong>. Many PCs sold today have about 8 to 32 GB of memory. More room lets you have more things open comfortably.</p>",
              image=pic("computer-part-memory.jpg", "A long blue memory module (RAM) with a row of black chips and gold contacts along the bottom edge.", 640, 166),
              terms=[term("Memory (RAM)", "Holds what the computer is using right now.", "Your open programs and the work on the screen")]),
        learn("Storage",
              "<!--term--><p>A <strong>file</strong> is one saved thing, such as a photo or a letter.</p>"
              "<p>An <strong>SSD</strong> (solid-state drive) has no moving parts and is fast. A <strong>hard disk</strong> stores things on spinning discs and is slower.</p>"
              "<p>Storage is usually much bigger than memory, often 256 GB to 2 TB. One <strong>terabyte (TB)</strong> is about 1,000 GB.</p>"
              + wrong("<strong>\"My computer says storage is full, so I need more memory.\"</strong> Full storage and too little memory are different problems.", title="Easy to mix up"),
              image=pic("computer-part-storage-drives.jpg", "A large thick hard disk drive next to a small thin solid-state drive.", 640, 345),
              terms=[term("Storage", "Keeps your files and programs, even when the power is off.")]),
        learn("Think of a kitchen",
              "<p>The <strong>processor</strong> is like a cook who follows recipes. <strong>Memory</strong> is like the worktop: the things in use are laid out within reach. <strong>Storage</strong> is like the cupboard, where things wait until needed.</p>"
              "<p>A bigger worktop lets the cook have more out at once.</p>"
              "<p>The comparison stops here. Opening a file does not empty the cupboard: the computer puts a <em>copy</em> on the worktop. And when the power goes, the worktop is wiped clear, so unsaved changes are lost.</p>",
              image=pic("kitchen-comparison.svg", "A kitchen where the cook stands for the processor, the worktop for memory and the cupboard for storage.")),
        point_task("Your turn: name the inside parts",
                   "<p>Show Tess where each part is. Find the part named above the drawing.</p>",
                   "inside", ["processor", "memory", "storage", "motherboard", "powersupply", "fan", "graphics"],
                   ["Choose the processor.", "Choose the memory.", "Choose the storage drive.", "Choose the large main board.", "Choose the power supply.", "Choose the fan.", "Choose the graphics card."],
                   "A wrong choice tells you what that part is, so you can try another."),
        quiz("Tess types a seed list but has not saved it. The power goes off. Why might the list be lost?",
             ["It was only in memory, which empties without power", "It was only in storage, which empties without power", "It was only on the screen, which keeps every file", "It was only in the graphics part, which keeps every file"],
             "Unsaved work is held in memory. Saving puts a copy in storage, which keeps it with the power off. Some programs save for you, but do not count on it."),
        learn("What you know now",
              "<p>You know the three parts people talk about most. Next, you will see how all the parts work as a team.</p>",
              remember=["The processor follows instructions.", "Memory holds what is in use now. It empties when the power goes.", "Storage keeps files with the power off.", "Leave computer cases closed."]),
    ),

    lesson("how-parts-work-together", "How the Parts Work Together", "Follow information from input to output, and tell hardware from software.",
        learn("In, work, out",
              "<p>Most jobs on a computer follow the same path.</p>"
              + steps("<strong>Input</strong> comes first.", "<strong>Processing:</strong> the processor works on it, using memory.", "<strong>Output</strong> comes last.")
              + "<!--term--><!--term-->"
              + "<p>Tess presses keys (input). The computer works out which letters they are (processing). The letters appear on the screen (output). It happens so fast that it seems instant.</p>",
              image=pic("input-process-output.svg", "Input leads to processing and then output, with storage joined to processing."),
              terms=[term("Input", "Information that goes into the computer.", "A key you press"),
                     term("Output", "The result that comes out to you.", "Words on the screen")]),
        learn("And keep it",
              "<p>There is one more part to the path: <strong>storage</strong>. It keeps information so that you can use it another day.</p>"
              "<p>On Monday, Tess types a list of helpers and saves it. The list goes into storage. On Friday, Tess opens it again. The computer reads it from storage, puts a copy in memory and shows it on the screen.</p>"
              "<p>You will learn to save and find files in a later section.</p>"),
        learn("Which way does it go?",
              "<p>An <strong>input device</strong> sends information into the computer. A keyboard, mouse, touchpad, microphone, camera and scanner all do this. A <strong>scanner</strong> makes a computer picture of a paper page.</p>"
              "<p>An <strong>output device</strong> gives information out: a screen, speakers, headphones or a printer.</p>"
              "<p>Some do both. A <strong>touch screen</strong> shows pictures and also feels your finger. A headset with a microphone lets you listen and talk.</p>"),
        match_task("Sort Tess's equipment",
                   "<p>Is each thing for input, output or storage? Choose a card, then its box.</p>",
                   [("in", "Input"), ("out", "Output"), ("keep", "Storage")],
                   [("keyboard", "Keyboard", "in", "A keyboard sends your typing into the computer, so it is input."),
                    ("mic", "Microphone", "in", "A microphone takes sound into the computer, so it is input."),
                    ("scanner", "Scanner", "in", "A scanner takes a picture of paper into the computer, so it is input."),
                    ("speakers", "Speakers", "out", "Speakers send sound out to you, so they are output."),
                    ("printer", "Printer", "out", "A printer sends your work out on paper, so it is output."),
                    ("screen", "Monitor", "out", "This monitor shows results to you, so it is output."),
                    ("ssd", "SSD", "keep", "An SSD keeps files, so it is storage."),
                    ("stick", "Memory stick", "keep", "A memory stick keeps files and carries them, so it is storage. It is not the computer's memory.")],
                   ["Put the keyboard, microphone and scanner in Input.", "Put the speakers, printer and monitor in Output.", "Put the SSD and memory stick in Storage."],
                   "Does it send something in, give something out, or keep something?"),
        learn("Hardware and software",
              "<!--term--><!--term--><p>An <strong>app</strong> is a program for doing a job, such as writing or drawing.</p>"
              "<!--term--><p>In this course the operating system is <strong>Windows 11</strong>.</p>"
              "<p>Hardware needs software to tell it what to do.</p>",
              terms=[term("Hardware", "The parts of a computer you can touch.", "The screen, the keyboard, the processor"),
                     term("Software", "The programs: instructions that you cannot hold in your hand."),
                     term("Operating system", "The main software. It runs the computer and lets your apps work.", "Windows 11")]),
        match_task("Hardware or software?",
                   "<p>Help Tess put each one in the right box.</p>",
                   [("hard", "Hardware"), ("soft", "Software")],
                   [("mouse", "Mouse", "hard", "You can hold a mouse, so it is hardware."),
                    ("cpu", "Processor", "hard", "A processor is a part you could touch, so it is hardware."),
                    ("print", "Printer", "hard", "A printer is a machine you can touch, so it is hardware."),
                    ("win", "Windows 11", "soft", "Windows 11 is a set of instructions, so it is software."),
                    ("calc", "Calculator app", "soft", "The app on the screen is a program, so it is software. A pocket calculator would be hardware."),
                    ("paint", "Drawing app", "soft", "A drawing app is a program, so it is software.")],
                   ["Put the mouse, processor and printer in Hardware.", "Put Windows 11 and the two apps in Software."],
                   "Could you pick it up? Then it is hardware."),
        fill("Complete the path that Tess's list takes.",
             ["Typing on the keyboard is [[input]].",
              "The [[processor]] does the working out.",
              "Words showing on the screen are [[output]].",
              "Saving the list puts it in [[storage]]."],
             ["monitor", "software", "printer"],
             "Input, processing, output and storage: you can follow almost any computer job with these four."),
        quiz("Which of these is software?",
             ["The app that Tess types a list in", "The keys that Tess presses to type", "The drive that holds the saved list", "The screen that shows Tess the list"],
             "An app is a set of instructions, so it is software. The keys, drive and screen are parts you can touch, so they are hardware."),
        learn("What you know now",
              "<p>You can follow information through a computer. That helps when something goes wrong, because you can ask which part of the path has stopped.</p>"
              + wrong("<strong>\"I cannot hear anything.\"</strong> Sound is output. Check that the speakers or headphones are on and the sound is not turned off."),
              remember=["Input goes in, the processor works on it, output comes out.", "Storage keeps it for later.", "Hardware you can touch. Software is the instructions."]),
    ),

    lesson("computer-section-1-quiz-and-project", "Section 1 Quiz and Project", "Check what you have learned, then sort a whole set of parts for Tess.",
        quiz("What does a computer follow to do its work?",
             ["Instructions, called programs", "Its own choices and feelings", "The order the parts were made", "Whatever is written on the case"],
             "A computer does what its programs tell it to do."),
        quiz("Which computer folds shut and can run on a battery?",
             ["A laptop computer", "A desktop computer", "An all-in-one computer", "A server computer"],
             "A laptop has its screen in the lid and carries a battery."),
        quiz("On a desktop with a separate case, where is the processor?",
             ["Inside the case", "Inside the monitor", "Inside the mouse", "Inside the keyboard"],
             "The case holds the motherboard, processor, memory and storage."),
        quiz("Which part keeps your photos when the computer is switched off?",
             ["The storage drive", "The memory, or RAM", "The processor chip", "The cooling fan"],
             "Storage keeps files without power. Memory is emptied."),
        quiz("Which of these is an input device?",
             ["A microphone", "A loudspeaker", "A printer", "A monitor"],
             "A microphone sends sound into the computer. The other three give information out."),
        quiz("What is Windows 11?",
             ["The main software that runs the PC", "The main board that joins the parts", "The glass screen that shows pictures", "The drive that stores all your files"],
             "Windows 11 is an operating system. It runs the computer and lets apps work."),
        fill("Finish Tess's notes.",
             ["Parts you can touch are [[hardware]].",
              "Programs are [[software]].",
              "[[Memory]] holds what is in use now.",
              "[[Storage]] keeps files for later."],
             ["Scanner", "battery", "router"],
             "These four words will help you when you read about any computer."),
        match_task("Project: the whole team",
                   "<p>Tess has spread out some notes on the potting table and wants to know what each part does. Put all nine cards in the right boxes.</p>",
                   [("in", "Takes information in"), ("work", "Works on it now"), ("out", "Gives results out"), ("keep", "Keeps it for later")],
                   [("keyboard", "Keyboard", "in", "A keyboard sends your typing into the computer."),
                    ("webcam", "Webcam", "in", "A webcam takes pictures into the computer."),
                    ("cpu", "Processor", "work", "The processor does the working out."),
                    ("ram", "Memory (RAM)", "work", "Memory holds what is in use now, and empties without power."),
                    ("screen", "Monitor", "out", "A monitor shows you the results."),
                    ("headphones", "Headphones", "out", "Headphones send sound out to you."),
                    ("printer", "Printer", "out", "A printer puts your results on paper."),
                    ("ssd", "SSD", "keep", "An SSD keeps files with the power off."),
                    ("card", "Memory card", "keep", "Despite its name, a memory card is storage: it keeps files with the power off.")],
                   ["Put the keyboard and webcam in Takes information in.", "Put the processor and memory in Works on it now.", "Put the monitor, headphones and printer in Gives results out.", "Put the SSD and memory card in Keeps it for later."],
                   "One card has a name that may trick you. Ask if it keeps files when the power is off.",
                   project=True),
        learn("What you know now",
              "<p>Well done. You have finished the first section, and Tess now knows what is on the desk and inside the case. Next comes setting the computer up and switching it on.</p>"
              "<p>Want more? When you are confident with the basics, try our <a href=\"../windows-course/index.html\">Windows 11 course</a>.</p>",
              remember=["Computers follow programs.", "Input, processing, output and storage work as a team.", "Memory is for now. Storage is for later."]),
    ),
]

if __name__ == "__main__":
    write(1, L)
