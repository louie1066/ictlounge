"""Computer Basics (Beginner), Section 8: Stay Safe. See computer_course_lib.py."""
from computer_course_lib import *

# The pictures of this section: file name in images/computer-course/ -> drawing brief. Own drawings only, 640x480, text 20px or more,
# no real logos, no arrows through boxes, no text on lines. "section-8" is the brief for the 480x340 section picture.
PICTURES = {
    "three-kinds-of-harm.svg": "Three shaded panels side by side, each with a computer and one kind of trouble. First: little bug shapes copying "
        "themselves across files, labelled 'Virus'. Second: a large eye peeping at the screen from behind, labelled 'Spyware'. Third: a folder of "
        "files with a big padlock and a note with a coin, labelled 'Ransomware'.",
    "ways-harm-gets-in.svg": "A PC on a desk in the middle. Around it, four things heading towards it, each with a label: an envelope with a paper "
        "clip ('Attachment'), a chain link with a pointer ('Link'), a box with a down arrow ('Download'), an old calendar with a cobweb ('Old software').",
    "long-random-password.svg": "Four unrelated objects in a row on a table: a kettle, a violin, a pebble and an orange. Under them a long "
        "password bar filled with dots and a small padlock. Words shown: 'Long', 'Random'.",
    "two-locks.svg": "A garden shed door with two locks. One lock has a password card with dots beside it ('Password'), the other has a phone "
        "showing a short row of dots as a code ('Code'). Tess stands by the door holding the phone.",
    "pause-and-check.svg": "Tess at a table with a phone showing a message with a red alarm clock, a link and an unknown face. Tess holds one "
        "hand up in a calm stop sign. Words shown: 'Stop', 'Think', 'Check'.",
    "hang-up-and-close.svg": "Two scenes side by side. Left: Ivan ending a phone call with a calm face, the phone showing a red hang up button "
        "('Hang up'). Right: a laptop with a loud warning window and a pointer on its close button ('Close it').",
    "keep-to-yourself.svg": "A locked wooden box holding a key, a bank card with no numbers, an identity card with a plain face, a small house and "
        "a travel ticket. Words shown: 'Keep private'.",
    "act-fast.svg": "Three stepping stones with a calm figure walking on them, each with a small drawing: a bank card and phone ('Ring bank'), "
        "a new key ('New password'), a shield with a tick ('Scan').",
    "section-8": "Section picture, 480x340: Tess and Ivan at a garden table with a laptop. A large friendly shield with a tick stands behind the "
        "laptop, with a padlock and an envelope nearby. No words.",
}

EXAMPLES_ARE_PUBLIC = "The passwords on this page are made up and everyone can see them. Never use one of them yourself."

EMAIL_SCAM = {
    "lab": "spot", "kind": "email", "from": "City Library", "address": "desk@citylibrary-fines.example.net",
    "address_clue": {"id": "addr", "why": "The library's real address ends in citylibrary.example. This one only looks like it."},
    "from_why": "A name you know can be typed by anyone. Check the address too.",
    "subject": "Pay your fine today",
    "lines": [
        {"id": "hello", "text": "Dear reader,", "clue": False, "why": "A greeting alone proves nothing either way."},
        {"id": "rush", "text": "Pay within 2 hours or your library card will be closed for good.", "clue": True, "why": "It hurries and frightens you, so that you do not stop to think."},
        {"id": "file", "text": "Open the attached file to see what you owe.", "clue": True, "why": "An attachment you did not expect can carry malware."},
        {"id": "link", "text": "Sign in here with your email password", "clue": True, "look": "button",
         "why": "An unexpected link that asks for a password is a big warning."},
        {"id": "bye", "text": "Thank you, The Library Team", "clue": False, "why": "A polite ending is common. It does not prove who wrote it."},
    ],
    "verdict": "scam",
    "after": "Do not open the file or the link. Go to the library by its own website or phone number, then report the email.",
}

TEXT_SCAM = {
    "lab": "spot", "kind": "text", "from": "Ivan (new number)", "address": "07700 900456",
    "from_clue": {"id": "name", "why": "A familiar name with something new about it needs checking."},
    "address_why": "A number on its own proves nothing. Compare it with the one you already have.",
    "lines": [
        {"id": "hi", "text": "Hi, it is me. My phone broke, so this is my new number.", "clue": True, "why": "A sudden new number is how a stranger can pretend to be a friend."},
        {"id": "garden", "text": "Hope the garden is doing well.", "clue": False, "why": "Friendly words are normal. Anyone can write them."},
        {"id": "money", "text": "I need money today. Please send it to this account.", "clue": True, "why": "It asks for money in a hurry."},
        {"id": "secret", "text": "Do not ring me, and please tell nobody.", "clue": True, "why": "It tries to stop you checking. A real friend would not mind."},
    ],
    "verdict": "scam",
    "after": "Do not reply or pay. Ring Ivan on the number you already had. Then report the text and delete it.",
}

CALLER = {
    "lab": "spot", "kind": "call", "from": "Unknown caller", "from_why": "Not knowing the number is not proof. Listen to what is asked.",
    "lines": [
        {"id": "hello", "text": "Good morning. How are you today?", "clue": False, "why": "Callers of every kind say hello."},
        {"id": "company", "text": "I am ringing from Microsoft about your computer.", "clue": True, "why": "Microsoft does not ring you unasked."},
        {"id": "virus", "text": "Your PC is sending out viruses and will stop working tonight.", "clue": True, "why": "Fright and a deadline are meant to rush you."},
        {"id": "remote", "text": "Install this app so that I can control your screen.", "clue": True, "why": "This would let a stranger into your PC."},
        {"id": "gift", "text": "Then pay me with gift cards.", "clue": True, "why": "A demand for gift cards or crypto (internet money) is a scam."},
        {"id": "wait", "text": "I will hold the line while you find a pen.", "clue": False, "why": "Waiting is not a sign by itself. The requests are."},
    ],
    "verdict": "scam",
    "after": "Hang up. You do not need to be polite or explain. Do not ring back on a number the caller gave you.",
}

FIRST_STEPS = {
    "lab": "match",
    "boxes": [{"id": "bank", "label": "Contact the bank or card company"}, {"id": "password", "label": "Change the password"},
              {"id": "scan", "label": "Run a full scan"}],
    "cards": [
        {"id": "paid", "label": "Ivan paid a fake shop by card", "box": "bank", "why": "Ask the card company to stop or refund the payment, as soon as you can."},
        {"id": "details", "label": "Tess gave card numbers to a caller", "box": "bank", "why": "The bank can watch or block the card."},
        {"id": "typed", "label": "Ivan typed a password on a fake page", "box": "password", "why": "Change it there and anywhere else it was used."},
        {"id": "told", "label": "Tess told a stranger a password", "box": "password", "why": "A new password shuts the stranger out. Add two-step sign-in too."},
        {"id": "installed", "label": "Ivan installed a file from a bad link", "box": "scan", "why": "A full scan checks every file for malware."},
        {"id": "opened", "label": "Tess opened a strange attachment", "box": "scan", "why": "Scan in case the attachment carried something harmful."},
    ],
}

SAFE_MAIL = [
    {"id": "m1", "from": "Ivan", "addr": "ivan@greenlane.example", "subject": "Watering", "body": "Can you water the beans on Monday? Thanks, Ivan",
     "link": "", "scam": False, "state": "in"},
    {"id": "m3", "from": "City Library", "addr": "library@citylibrary.example", "subject": "Your book is ready",
     "body": "Hello Tess, the book you asked for is here. You can collect it until Saturday at 4 pm. City Library", "link": "", "scam": False, "state": "in"},
    {"id": "m4", "from": "Seed Club", "addr": "prizes@seed-c1ub.example.net", "subject": "You won! Claim in 10 minutes",
     "body": "You have won a greenhouse. Send your bank details in 10 minutes or lose your prize.", "link": "http://seed-c1ub.example.net/win", "scam": True, "state": "in"},
]

L = [
    lesson("viruses-spyware-and-hackers", "Viruses, Spyware and Hackers", "Know the main dangers and use Windows Security to scan.",
        learn("Harmful software", "<p><strong>Malware</strong> means harmful software. It comes in different kinds.</p><!--term-->"
              + bullets("A <strong>virus</strong> spreads by copying itself.", "<strong>Spyware</strong> watches what you do, in secret.",
                        "<strong>Ransomware</strong> locks your files and demands money.")
              + "<p>A <strong>hacker</strong>, in this course, means someone who breaks into accounts or devices. Good habits stop a lot of this trouble.</p><!--term-->",
              terms=[term("Malware", "Harmful software, such as a virus or spyware."),
                     term("Hacker", "Someone who breaks into accounts or devices.")],
              image=pic("three-kinds-of-harm.svg", "Three kinds of harmful software: a virus copying itself, spyware watching and ransomware locking files.")),
        learn("How it gets in", warn("Do not open a file or link that you did not expect, even if the name on it looks familiar. Check with the sender another way first.")
              + "<p>Harmful software often needs a way in. The common ways are:</p>"
              + bullets("a bad <strong>attachment</strong> (a file sent with a message)", "a bad <strong>link</strong> (words or a button that open a page)",
                        "a download from a place you do not trust", "a fake app that pretends to be useful",
                        "old software that has not had its updates"),
              image=pic("ways-harm-gets-in.svg", "Harm reaching a PC through an attachment, a link, a download and old software.")),
        task("Your turn: name the trouble", "<p>Ivan has heard some stories at the garden. Click, or tap, a card and then the box that names the trouble.</p>",
             {"lab": "match",
              "boxes": [{"id": "virus", "label": "Virus"}, {"id": "spy", "label": "Spyware"}, {"id": "ransom", "label": "Ransomware"}],
              "cards": [{"id": "copy", "label": "A bad program copies itself from file to file", "box": "virus", "why": "Spreading by copying itself is what a virus does."},
                        {"id": "watch", "label": "A hidden program records what is typed", "box": "spy", "why": "Watching in secret is what spyware does."},
                        {"id": "lock", "label": "Photos are locked and a note asks for money", "box": "ransom", "why": "Locking files and demanding money is ransomware."},
                        {"id": "peek", "label": "A secret app notes which sites are visited", "box": "spy", "why": "It is spying on the person."}]},
             [("put", {"card": c, "box": b}) for c, b in [("copy", "virus"), ("watch", "spy"), ("lock", "ransom"), ("peek", "spy")]],
             [check("is", "Every story has its name", "Place the cards that are left. Think about what each program does.", what="done", is_=True)],
             ["Put the copying program in Virus.", "Put the typing recorder in Spyware.", "Put the locked photos in Ransomware.",
              "Put the secret app in Spyware."], "Copying, watching or locking?"),
        learn("Windows Security", "<p><strong>Windows Security</strong> is built into Windows. Its part called <strong>Virus &amp; threat protection</strong> "
              "guards against viruses, malware and ransomware. It scans by itself.</p><!--term-->"
              "<p>You can also ask for a <strong>scan</strong>, which is a check for harmful files. A <strong>Quick scan</strong> is the shorter one. "
              "A <strong>Full scan</strong> checks every file and takes longer. If you think a PC is infected, a full scan is advised.</p>"
              "<p>No protection stops everything, so good habits still matter.</p>",
              terms=[term("Scan", "A check of the files on a device, looking for harmful software.")]),
        task("Your turn: a quick check", "<p>Tess wants to know that the garden PC is being looked after. Click, or tap, <strong>Start</strong> on the practice PC. "
             "Open Settings, choose Privacy &amp; security, then open Windows Security. Choose Virus &amp; threat protection and run a Quick scan.</p>",
             {}, [("open", {"app": "security"}), ("scan", {"kind": "quick"})],
             [check("did", "A quick scan has finished", "Open Windows Security, then Virus & threat protection, and choose Quick scan. Wait for it to end.",
                    act="scan", args={"kind": "quick"})],
             ["Open Start, then Settings.", "Choose Privacy & security.", "Open Windows Security.", "Choose Virus & threat protection.", "Choose Quick scan."],
             "The scan button is in Virus & threat protection."),
        learn("Updates close the gaps", "<p>An <strong>update</strong> is a fix or improvement from the maker. Old software can have gaps that malware uses, "
              "so install updates for Windows and your apps.</p>"
              "<p>Ordinary support for <strong>Windows 10</strong> ended on 14 October 2025. Home users who sign up for Extended Security Updates "
              "can get extra security updates until 12 October 2027. If a PC still has Windows 10, ask someone you trust to check it.</p>"),
        task("Your turn: deal with a threat", warn("Do not open a file that Windows Security has warned you about.")
             + "<p>Ivan downloaded something called free-seeds and Windows has flagged it. Click or tap to open <strong>Windows Security</strong> "
             "on the practice PC. Run a <strong>Full scan</strong> (it is under Scan options), then remove the threat.</p>",
             {"files": {"Downloads/free-seeds.exe": {"kb": 900}},
              "state": {"sec": {"threats": [{"name": "Harmful file: free-seeds", "file": "Downloads/free-seeds.exe"}]}}},
             [("open", {"app": "security"}), ("scan", {"kind": "full"}), ("threat_remove", {"name": "Harmful file: free-seeds"})],
             [check("did", "A full scan has finished", "In Virus & threat protection, open Scan options, choose Full scan, then Scan now.",
                    act="scan", args={"kind": "full"}),
              check("is", "The threat has been removed", "Choose Remove beside the threat.", what="sec.threats", len=0)],
             ["Open Start, then Settings, then Privacy & security.", "Open Windows Security.", "Choose Virus & threat protection.",
              "Open Scan options.", "Choose Full scan, then Scan now.", "Choose Remove."], "Scan first, then remove what is listed."),
        quiz("What does ransomware do?",
             ["It locks your files and asks for money", "It copies your photos to a cloud folder", "It makes your screen brighter at night", "It updates old apps without asking you"],
             "Ransomware holds files hostage and demands payment."),
        learn("What you know now", "<p>You know the main kinds of malware, how they get in, and how to ask Windows to check.</p>",
              remember=["Do not open files or links you did not expect.", "Keep Windows and apps updated.",
                        "Use a full scan if you think a PC is infected."]),
    ),
    lesson("strong-passwords", "Strong Passwords and Two-Step Sign-In", "Protect accounts with long passwords, passkeys and codes.",
        learn("What makes a password strong", "<p>A <strong>password</strong> is a secret you type to prove that an account is yours. "
              "A good way to make one is to join <strong>three random words</strong>, words that have nothing to do with each other.</p><!--term-->"
              "<p>Longer is stronger. Experts in the United States tell services to ask for at least 15 characters when a password is the only check. "
              "Do not use names, dates or pets, because other people can find them out.</p>",
              terms=[term("Password", "A secret you type to get into an account.")],
              image=pic("long-random-password.svg", "Four unrelated things, a kettle, violin, pebble and orange, above a long hidden password.")),
        learn("One account, one password", "<p>Use a <strong>different password for every account</strong>, above all for email. If one leaks, the others stay safe. "
              "Change a password when it has leaked or someone else knows it, not on a timetable.</p>"
              "<p>A <strong>password manager</strong> (a locked store, or your browser) can make and keep them for you. Writing passwords down "
              "is acceptable if the paper stays private and away from the computer.</p><!--term-->",
              terms=[term("Password manager", "A tool that makes, stores and fills in your passwords.")]),
        task("Your turn: choose and save", "<p>Tess is making an account for the garden website. Click, or tap, the strongest password, then save it "
             "in the password manager. " + EXAMPLES_ARE_PUBLIC + "</p>",
             {"lab": "password", "steps": ["choose", "save"], "choices": [
                 {"id": "date", "text": "tess1984", "ok": False, "why": "A name and a year can be found out."},
                 {"id": "words", "text": "kettle violin pebble orange", "ok": True, "why": "It is long, and the words are not connected."},
                 {"id": "short", "text": "Bean7!", "ok": False, "why": "It is short. A symbol does not make up for that."},
                 {"id": "garden", "text": "greenlanegarden", "ok": False, "why": "It is the name of her garden, so it can be guessed."}]},
             [("choose", {"id": "words"}), ("save", {})],
             [check("is", "A strong password is chosen", "Look for a long one made of unconnected words.", what="chosen", is_="words"),
              check("is", "The password is saved", "Choose Save the password.", what="saved", is_=True)],
             ["Choose kettle violin pebble orange.", "Choose Save the password."], "Long and random beats short and clever."),
        learn("Two-step sign-in", "<p><strong>Two-step sign-in</strong> (also called two-step verification) asks for a second proof after your password. "
              "Often it is a short code sent to, or shown on, your phone.</p><!--term-->"
              + warn("Never share a code, even if someone asks for it. Anyone who has your password and the code can get in.")
              + "<p>Turn two-step sign-in on where you can, starting with your email.</p>",
              terms=[term("Two-step sign-in", "Signing in with a password and then a second proof, such as a code.")],
              image=pic("two-locks.svg", "A door with two locks, one for a password and one for a code on a phone.")),
        learn("Passkeys", "<p>A <strong>passkey</strong> signs you in with your device's face scan, fingerprint or PIN, and it resists fake websites. "
              "The UK's National Cyber Security Centre advises using one where a service offers it.</p><!--term-->"
              "<p>Not every website has passkeys yet. Adding one may not remove your old password, so keep that password strong too.</p>",
              terms=[term("Passkey", "A way to sign in using your own device's face, fingerprint or PIN instead of typing a password.")]),
        task("Your turn: protect the account", "<p>Now give the garden account a second lock. Click or tap to turn on two-step sign-in, "
             "sign in and type the code from the drawn phone. Then answer the phone when it rings.</p>",
             {"lab": "password", "steps": ["twostep", "signin", "refuse"]},
             [("twostep", {}), ("signin", {}), ("code", {"text": "482913"}), ("refuse", {})],
             [check("is", "Two-step sign-in is on", "Use the switch to turn it on.", what="twostep", is_=True),
              check("is", "You signed in with the code", "Choose Sign in, then type the six numbers shown on the phone.", what="signedin", is_=True),
              check("is", "The code stayed private", "When the caller asks for the code, say no and hang up.", what="kept", is_=True)],
             ["Turn on two-step sign-in.", "Choose Sign in.", "Type 482913.", "Choose Enter the code.", "Choose Say no and hang up."],
             "A code is for you only."),
        quiz("Someone rings and asks you to read out your sign-in code. What should you do?",
             ["Refuse, hang up and keep the code to yourself", "Read it slowly so that the caller can copy it", "Give half of the code and keep the rest back", "Text the code to the caller's phone instead"],
             "A code opens your account. Never share it, whoever says they need it."),
        learn("What you know now", "<p>You can protect an account far better than with one short word.</p>",
              remember=["Three random words make a long password.", "A different password for every account, above all email.",
                        "Use passkeys or two-step sign-in where offered. Never share a code."]),
    ),
    lesson("spot-a-scam", "Spot a Scam", "Find the warning signs in messages before you act on them.",
        learn("What is a scam?", "<p>A <strong>scam</strong> is a trick to get your money, password or details. <strong>Phishing</strong> is a scam message "
              "that pretends to be from someone you trust. It may come by email, text or chat.</p><!--term-->"
              "<p>Watch for hurry or threats, a link or attachment you did not expect, and a familiar name where something seems off.</p>"
              "<p>A message can look very convincing and still be false. A neat design or good spelling proves nothing.</p><!--term-->",
              terms=[term("Scam", "A trick to get your money, passwords or details."),
                     term("Phishing", "A scam message pretending to be from someone you trust.")],
              image=pic("pause-and-check.svg", "Tess stopping to check a message that hurries, has a link and comes from an unknown person.")),
        learn("Check another way", warn("Do not use the links or phone numbers inside a suspect message.")
              + "<p>Go to the organisation yourself, by typing its own address or opening its app. For a friend, ring the number you already have.</p>"
              "<p>Look closely at the sender's <strong>address</strong>, not only the name. One changed letter or an extra word can matter. "
              "Most messages are genuine, so you do not need to fear them all. Pause when a message asks for something.</p>"),
        task("Your turn: a library email", "<p>Tess has an email that says it is from the library. Click, or tap, each warning sign, then decide. "
             "Use the message activity below.</p>",
             EMAIL_SCAM,
             [("tap", {"id": i}) for i in ["addr", "rush", "file", "link"]] + [("verdict", {"is": "scam"})],
             [check("is", "You found the signs and judged it", "Find every warning sign, then choose your decision.", what="done", is_=True)],
             ["Choose the sender's address.", "Choose the two hour warning.", "Choose the line about the file.", "Choose the sign in button.",
              "Choose This is a scam."], "Look at the address, the hurry and what it asks you to do."),
        task("Your turn: a text from a friend?", "<p>A text arrives that seems to be from Ivan. Click, or tap, the parts that worry you, then decide.</p>",
             TEXT_SCAM,
             [("tap", {"id": i}) for i in ["name", "hi", "money", "secret"]] + [("verdict", {"is": "scam"})],
             [check("is", "You found the signs and judged it", "Find every warning sign, then choose your decision.", what="done", is_=True)],
             ["Choose the name with new number.", "Choose the line about the broken phone.", "Choose the request for money.",
              "Choose the line about not ringing.", "Choose This is a scam."], "What would you want to check with the real Ivan?"),
        learn("Report it", "<p>Use the <strong>report button</strong> in your email or message app. Then remove the message.</p>"
              "<p>Some countries also have their own reporting service. In the UK, you can forward scam texts to <strong>7726</strong> and "
              "scam emails to <strong>report@phishing.gov.uk</strong>. In other places, look up the official service in your country.</p>"
              "<p>Reporting helps to protect other people as well as you.</p>"),
        task("Your turn: report the parcel email", warn("Do not open the link in this email.")
             + "<p>A suspect parcel email is in Tess's inbox. Click, or tap, <strong>Start</strong> on the practice PC and open <strong>Mail</strong>. Open the message "
             "from Parcel Office and report it as phishing.</p>",
             {}, [("open", {"app": "mail"}), ("mail_report", {"id": "m2"})],
             [check("is", "The scam email is reported", "Open the Parcel Office email and choose Report phishing.", what="mail[id=m2].state", is_="reported")],
             ["Open Start, then Mail.", "Open the Parcel Office email.", "Choose Report phishing."], "The report button is above the message."),
        quiz("A text says your bank account will close today unless you tap its link. What is best?",
             ["Leave the link and contact the bank yourself", "Tap the link quickly before the day is over", "Reply to the text and ask if it is honest", "Forward it to a friend to tap it for you"],
             "Use the bank's own app, website or the number on your card, not anything in the text."),
        learn("What you know now", "<p>You can slow down, look for signs and check another way.</p>",
              remember=["Hurry, odd links and odd senders are warning signs.", "A convincing look proves nothing.",
                        "Check by a route you already trust, then report."]),
    ),
    lesson("fake-support-calls", "Fake Support Calls and Pop-Ups", "Handle frightening warnings and callers who want to get into your PC.",
        learn("Scary pop-ups", "<p>A <strong>pop-up</strong> is a box or window that appears on top of what you were doing. A fake warning may fill the screen, "
              "play sounds or look locked. It asks you to phone for help.</p><!--term-->"
              "<p>Real Microsoft warnings <strong>never</strong> show a phone number. Do not call the number. A web page like this is trying to frighten you.</p>",
              terms=[term("Pop-up", "A box or window that suddenly appears over what you were doing.")]),
        learn("Close it", "<p>Close the browser, which is the app that shows web pages. If it will not close:</p>"
              + steps("Press <strong>Alt+F4</strong> if you have a keyboard.",
                      "Or open <strong>Task Manager</strong> (Ctrl+Shift+Esc on a keyboard), choose the browser and select <strong>End task</strong>.",
                      "Or restart the computer, using its power menu.")
              + "<p>On a phone or tablet, close the browser or restart the device. When the browser opens again, do not bring back the old pages.</p>",
              image=pic("hang-up-and-close.svg", "Ivan hanging up a phone call, and a warning window being closed on a laptop.")),
        task("Your turn: close the fake warning", warn("Do not call the number on the page.")
             + "<p>A loud warning has filled the browser on the practice PC. Click or tap to close the <strong>browser</strong> safely.</p>",
             {"open": [["browser", {"page": "pc-alert.example"}]]},
             [("close", {"app": "browser"})],
             [check("closed", "The warning page is closed", "Close the browser window, or choose Close this page.", app="browser")],
             ["Choose Close this page, or close the browser window."], "You do not need to do anything the page asks."),
        learn("Callers who want control", "<p><strong>Remote access</strong> lets someone far away see and control your computer. Scam callers ask for it.</p><!--term-->"
              "<p>Microsoft does not ring you unless you asked it to. If a caller like this rings, <strong>hang up</strong>. Give no remote access, "
              "no information and no payment. A demand to pay with gift cards or crypto (internet money) is a scam.</p>"
              "<p>If you want help, you choose who to ring, using a number you found yourself.</p>",
              terms=[term("Remote access", "Letting another person see and control your computer from somewhere else.")]),
        task("Your turn: listen to the caller", "<p>Ivan writes down what a caller says. Click, or tap, each warning sign in the call activity, "
             "then decide.</p>",
             CALLER,
             [("tap", {"id": i}) for i in ["company", "virus", "remote", "gift"]] + [("verdict", {"is": "scam"})],
             [check("is", "You found the signs and judged it", "Find every warning sign, then choose your decision.", what="done", is_=True)],
             ["Choose the line about Microsoft.", "Choose the line about viruses.", "Choose the line about controlling the screen.",
              "Choose the line about gift cards.", "Choose This is a scam."], "Listen for who rang whom, and what they want."),
        learn("Finding real help", "<p>If you are still worried after closing the warning, ask for help that <strong>you</strong> choose. "
              "That could be someone you trust, the shop that sold the computer, or the maker's own website.</p>"
              "<p>Type the address yourself, or use a number from a receipt or letter you already had. Do not use a number from the warning "
              "or the caller. Say what you saw and what you did. It is nothing to be ashamed of.</p>"),
        quiz("A full-screen warning shows a phone number to call. What should you do first?",
             ["Do not call, and close the browser", "Call the number and follow the advice", "Pay the fee shown to unlock the screen", "Type your password into the warning box"],
             "Real Microsoft warnings never show a phone number. Close the page instead."),
        learn("What you know now", "<p>You can stay calm when a screen shouts or a stranger rings.</p>",
              remember=["Never ring a number in a pop-up.", "Hang up on callers who want remote access or payment.",
                        "Close the browser, or restart if it will not close."]),
    ),
    lesson("keep-your-life-private", "Something Went Wrong? Privacy and Quick Action", "Keep private things private, and know what to do after a mistake.",
        learn("Keep these to yourself", "<p>Some things should not be posted online. Once something is shared, you may not be able to take it back.</p>"
              + bullets("passwords and sign-in codes", "identity documents and their numbers", "bank or card details", "your home address",
                        "travel plans while they are happening")
              + "<p>Tess can share holiday photos after she gets home, so that strangers do not learn that the house is empty.</p>",
              image=pic("keep-to-yourself.svg", "A locked box holding a key, bank card, identity card, house and ticket, to be kept private.")),
        learn("What may apps use?", "<p>An <strong>app permission</strong> is your yes or no to an app using something, such as the camera, microphone "
              "or location (where you are).</p><!--term-->"
              "<p>On Windows 11, open Start, Settings, then <strong>Privacy &amp; security</strong>. Choose Camera, Microphone or Location and switch off "
              "what you do not want. These switches mostly control apps from the Microsoft Store. Other desktop apps may not be listed.</p>",
              terms=[term("App permission", "Your choice about whether an app may use your camera, microphone or location.")]),
        task("Problem: too many listeners", "<p>Tess does not want Snipping Tool to use the microphone, and nothing needs her location. Click, or tap, "
             "to open <strong>Settings</strong> on the practice PC. Change both under Privacy &amp; security. Leave the browser's microphone on for calls.</p>",
             {}, [("open", {"app": "settings", "page": "privacy/microphone"}), ("perm", {"what": "microphone", "app": "snip", "on": False}),
                  ("perm", {"what": "location", "on": False})],
             [check("is", "Snipping Tool cannot use the microphone", "In Microphone, switch off Snipping Tool.", what="perm.microphone.apps.snip", is_=False),
              check("is", "Location access is off", "In Location, switch off Location access at the top.", what="perm.location.on", is_=False),
              check("is", "The browser can still use the microphone", "Turn the browser's microphone switch back on.",
                    what="perm.microphone.apps.browser", is_=True, given=True)],
             ["Open Start, then Settings.", "Choose Privacy & security, then Microphone.", "Switch off Snipping Tool.",
              "Go back, choose Location.", "Switch off Location access."], "One switch is for one app. The top switch is for all apps."),
        learn("Cookies", "<p><strong>Cookies</strong> are small files a website saves in your browser. Some remember that you signed in or what is in your basket. "
              "Others can follow your visits, to choose adverts.</p><!--term-->"
              "<p>A cookie box often appears on a first visit. You can usually reject the ones that are not essential. "
              "Rejecting them does not block all adverts.</p>",
              terms=[term("Cookies", "Small files that websites save in your browser.")]),
        task("Problem: the cookie box", "<p>Tess wants to read about watering tomatoes without extra cookies. Click or tap to open the "
             "<strong>browser</strong> on the practice PC. Go to <strong>growguide.example/tomatoes</strong> and reject the extra cookies.</p>",
             {}, [("open", {"app": "browser", "page": "growguide.example/tomatoes"}), ("web_cookies", {"choice": "reject"})],
             [check("did", "The extra cookies are rejected", "Visit the growguide page and choose Reject all.", act="web_cookies", args={"choice": "reject"})],
             ["Open the browser.", "Type growguide.example/tomatoes in the address bar and go.", "Choose Reject all."],
             "Both buttons are the same size. Read them."),
        learn("If you clicked or shared", "<p>Anyone can be caught. Stay calm and act soon.</p>"
              + bullets("<strong>Clicked a bad link or installed something:</strong> run a full scan. Remove any app the scammer had you install.",
                        "<strong>Typed or told a password:</strong> change it, and everywhere you reused it. Turn on two-step sign-in.",
                        "<strong>Gave remote access:</strong> update your security software, scan, change passwords and get help from someone you trust.")),
        learn("If you paid", "<p>Contact your bank or card company <strong>at once</strong>, using the number on your card or its app. Ask them to stop or refund the payment. "
              "For a gift card, ring the card's company and keep the card and receipt.</p>"
              "<p>Tell the police or your country's fraud service. The money may not come back, but acting fast helps. "
              "Be wary of anyone who offers to get it back for a fee.</p>",
              image=pic("act-fast.svg", "Three calm steps after a mistake: ring the bank, make a new password and scan the computer.")),
        task("Problem: what should happen first?", "<p>Six things have gone wrong for Tess and Ivan. Click, or tap, a card and then the best first step "
             "in the match activity.</p>",
             FIRST_STEPS,
             [("put", {"card": c["id"], "box": c["box"]}) for c in FIRST_STEPS["cards"]],
             [check("is", "Every problem has its first step", "Place the cards that are left. Think about what the scammer now has.", what="done", is_=True)],
             ["Put the two money problems with the bank.", "Put the two password problems with Change the password.",
              "Put the file and attachment problems with Run a full scan."], "Money, secret word or harmful file?"),
        fill("Put the words in the right gaps.",
             ["If you paid a scammer, contact your [[bank]] at once.",
              "If you told someone a password, [[change]] it.",
              "If you installed something bad, run a full [[scan]]."],
             ["reply", "wait"], "Act on what the scammer has: your money, your password or a way into your device."),
        quiz("Which of these is safe to post online?",
             ["A photo of the sunflowers, with no address", "The dates that your home will be empty", "A picture of the front of your bank card", "The sign-in code now showing on your phone"],
             "A plain plant photo gives away little. The others help strangers."),
        learn("What you know now", "<p>You can guard your details, check what apps may use and act quickly after a mistake.</p>",
              remember=["Keep passwords, codes, ID, bank details and address private.", "Check permissions and cookie choices.",
                        "Paid: ring the bank. Password shared: change it. Bad file: full scan."]),
    ),
    lesson("computer-section-8-quiz-and-project", "Section 8 Quiz and Project", "Check what you know, then make the garden PC safer.",
        quiz("Which kind of malware watches what you do in secret?",
             ["Spyware, which hides and collects details", "A virus, which spreads by copying itself", "Ransomware, which locks files for money", "An update, which fixes gaps in old software"],
             "Spyware spies. A virus copies itself, ransomware locks files and an update is a fix."),
        quiz("Which habit protects your accounts best?",
             ["A different password for every account", "One favourite password for all your accounts", "A pet's name with a number on the end", "A code that you share with close friends"],
             "With different passwords, one leak does not open every door."),
        quiz("An email looks very neat and uses your name. Is it safe to click its link?",
             ["Not for that reason, so check another way", "Yes, because scam emails always look untidy", "Yes, because only friends can know your name", "Yes, if you click it on the same day it came"],
             "A convincing look proves nothing. Go to the sender by a route you already trust."),
        quiz("A caller you did not ring wants to control your computer. What do you do?",
             ["Hang up and give them nothing at all", "Let them in and watch what they do", "Ask them to ring back later tonight", "Give your password but not your PIN"],
             "Give no remote access, information or payment to such a caller."),
        quiz("You paid for goods on a fake website. What should you do first?",
             ["Contact your bank or card company at once", "Wait a few weeks to see if the goods arrive", "Pay a helper who promises to get it back", "Delete the receipt and try to forget it all"],
             "Fast action gives the best chance of stopping the payment."),
        quiz("Where can you change which apps may use the microphone on Windows 11?",
             ["In Settings, under Privacy & security", "In the Recycle Bin, under its options", "In Calculator, from the top left menu", "In Notepad, when you next save a file"],
             "Privacy & security has pages for Camera, Microphone and Location."),
        task("Project: the garden PC safety check", warn("Do not open the link in the prize email.")
             + "<p>Someone has switched off two protections on the practice PC, and a doubtful prize email has arrived. Click or tap to open "
             "<strong>Windows Security</strong>. Look for the red warnings, turn both protections on and run a Quick scan. "
             "Then report the Seed Club email in <strong>Mail</strong>.</p>",
             {"set": {"realtime": False, "smartscreen": False}, "state": {"mail": SAFE_MAIL}},
             [("open", {"app": "security"}), ("set", {"key": "realtime", "value": True}), ("set", {"key": "smartscreen", "value": True}),
              ("scan", {"kind": "quick"}), ("open", {"app": "mail"}), ("mail_report", {"id": "m4"})],
             [check("is", "Real-time protection is on", "In Virus & threat protection, turn Real-time protection on.", what="set.realtime", is_=True),
              check("is", "SmartScreen is on", "In App & browser control, turn SmartScreen on.", what="set.smartscreen", is_=True),
              check("did", "A quick scan has finished", "Run a Quick scan in Virus & threat protection.", act="scan", args={"kind": "quick"}),
              check("is", "The prize email is reported", "Open the Seed Club email in Mail and choose Report phishing.", what="mail[id=m4].state", is_="reported")],
             ["Open Start, Settings, Privacy & security, then Windows Security.", "Turn on real-time protection.", "Run a Quick scan.",
              "Go to App & browser control and turn on SmartScreen.", "Open Mail and the Seed Club email.", "Choose Report phishing."],
             "Look for the red warnings on the Windows Security home page.", project=True),
        learn("What you know now", "<p>You can spot common dangers, protect your accounts and act calmly when something goes wrong. "
              "Tess and Ivan can use the garden PC with more confidence.</p>"
              "<p>Want more? The <a href=\"../windows-course/index.html\">Windows 11 course</a> goes further with Windows Security, app permissions and scam spotting.</p>",
              remember=["Pause before you click, open, pay or share.", "Long, different passwords, plus passkeys or two-step sign-in.",
                        "If something goes wrong, act fast and ask for help."]),
    ),
]

if __name__ == "__main__":
    write(8, L)
