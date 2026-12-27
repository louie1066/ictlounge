"""Windows 11 course, Section 9: Safe and Private. See win_course_lib.py."""
from win_course_lib import *

PICTURES = {
    "account-types.svg": "Two cards side by side. 'Administrator': a person shape with a key, lines 'Can change the whole PC' and 'Adds and removes people'. 'Standard user': a plain person shape, lines 'Uses apps and own files' and 'Cannot change things for others'.",
    "update-steps.svg": "Four boxes joined by arrows, left to right (or top to bottom): 'Check', 'Download and install', 'Restart', 'Up to date'. A small clock under 'Restart' with the words 'Choose a quiet time'.",
    "security-areas.svg": "Three shield-shaped or rounded cards with our own simple symbols: 'Virus and threat protection' with a magnifying glass and 'Scans files'; 'Firewall' with a wall and 'Guards the network'; 'SmartScreen' with a warning triangle and 'Warns about sites and downloads'.",
    "permission-switches.svg": "Three rows, each with a simple symbol and a large switch: a camera labelled 'Camera', a microphone labelled 'Microphone', a map pin labelled 'Location'. One switch is shown off with the word 'Off', the others 'On'. A caption: 'You choose which apps may use them'.",
    "scam-clues.svg": "A made-up email card from 'Moonlight Pay Office' with an odd address 'pay@m00nlight-pay.example.net', subject 'URGENT: pay on hold', and a button 'Click here'. Four numbered labels with leader lines: '1 Hurry', '2 Odd address', '3 Asks for a password', '4 Surprise link'.",
}

SECURITY_UPDATE = "Security update, October 2026"
PEOPLE = [{"name": "Riley", "kind": "administrator"}, {"name": "Noor", "kind": "administrator"}, {"name": "Visitor", "kind": "administrator"}]
BOUGHT_PRIZE = {"id": "m5", "from": "Lucky Prize Team", "addr": "win@prize-moonlight.example.net", "subject": "You have WON a new phone!",
                "body": "Claim today or lose it. Send us your name, address and bank details.", "link": "http://prize-moonlight.example.net/claim", "scam": True, "state": "in"}
MAILS = [
    {"id": "m1", "from": "Noor", "addr": "noor@moonlight.example", "subject": "Rota for Friday", "body": "Can you work on Friday evening? Thanks, Noor", "link": "", "scam": False, "state": "in"},
    BOUGHT_PRIZE,
    {"id": "m2", "from": "Omar", "addr": "omar@moonlight.example", "subject": "Snack order", "body": "We are low on lemonade. Please add it to the list.", "link": "", "scam": False, "state": "in"},
    {"id": "m4", "from": "Moonlight Pay Office", "addr": "pay@m00nlight-pay.example.net", "subject": "URGENT: your pay is on hold",
     "body": "Click the link in 1 hour or you will not be paid. Type your password to fix it.", "link": "http://m00nlight-pay.example.net/login", "scam": True, "state": "in"},
]
THREAT = "Unwanted app: Free Codec Pack"
INFECTED = {"files": {"Downloads/free-codec-pack.exe": {"kb": 6200}},
            "set": {"realtime": False, "firewall": False, "smartscreen": False},
            "state": {"apps": {"free-codec-pack": {"on": True}}}}

L = [
    lesson("accounts-and-pins", "Accounts and PINs", "Give each person their own sign-in, choose the right account type and look after PINs.",
        learn("Riley the safety helper", "<p>Noor has a new job for you: keep the front desk PC safe and private. That starts with <em>who</em> can get in.</p>"
              "<p>Each person should have their own <strong>account</strong>. Then their files and settings stay separate, and you can tell who did what.</p><!--term-->"
              "<p>On a school or work PC, only the people who look after it may be able to change these things.</p>",
              terms=[term("Account", "Your own place on a PC, with your own sign-in.")]),
        learn("Two kinds of account", table(["Kind", "Can do", "Who needs it"], ["Administrator", "Change the whole PC, add people", "The owner or the person in charge"], ["Standard User", "Use apps and change own settings", "Everyone else"])
              + "<!--term--><!--term--><p>Give people only what they need. If a standard account picks up something bad, it can do less harm.</p><p>The practice PC only asks for a name. A real PC usually asks for the person's Microsoft account email address, and only an administrator can add people.</p>",
              terms=[term("Administrator", "An account that can change the whole PC."), term("Standard User", "An account for everyday use, with fewer powers.")],
              image=pic("account-types.svg", "An administrator can change the whole PC, while a standard user can use apps and their own files."),
              cheat=cheat(("Settings > Accounts > Other users", "Add, change or remove accounts"))),
        quiz("A new weekend helper needs to use the ticket app and save notes. Which account should they have?",
             ["Standard User, with their own sign-in", "Administrator, with their own sign-in", "Riley's account, with Riley's own PIN", "Noor's account, with Noor's own PIN"],
             "A standard account does everyday jobs. Sharing someone else's PIN gives away their files and their powers."),
        learn("A good PIN", "<p>A PIN is only as good as it is secret. Avoid birthdays, 1234 and repeated numbers.</p>"
              + bullets("Change it at <strong>Settings</strong>, <strong>Accounts</strong>, <strong>Sign-in options</strong>.", "Some PCs can sign in with your face or a finger. This is called <strong>Windows Hello</strong>.", "Never tell anyone your PIN, even a kind caller who says they are support.")
              + "<!--term--><p>On the practice PC, never type a PIN that you really use.</p>",
              terms=[term("Windows Hello", "Sign-in with a PIN, your face or a finger.")],
              cheat=cheat(("Accounts > Sign-in options", "Change your PIN"))),
        learn("Try it: look around Accounts", "<p>Have a look, and change anything you like.</p>"
              + steps("Open <strong>Settings</strong>, then <strong>Accounts</strong>.", "Open <strong>Your info</strong> and read your account type.", "Open <strong>Other users</strong> and see who is there.", "Open <strong>Sign-in options</strong>."),
              win={}),
        task("Your turn: sort out the accounts", "<p>Two jobs from Noor:</p>"
             + steps("Add an account for <strong>Omar</strong> as a <strong>Standard User</strong>.", "Somebody made a <strong>Visitor</strong> account an administrator. Visitors no longer need one, so <strong>remove</strong> it."),
             {"state": {"accounts": PEOPLE}},
             [("account_add", {"name": "Omar", "kind": "standard"}), ("account_remove", {"name": "Visitor"})],
             [check("is", "Omar has a Standard User account", "Open Other users and add an account. Check the account type before you finish.", what="accounts[name=Omar].kind", is_="standard"),
              check("is", "The Visitor account is gone", "Use the Remove button next to Visitor on the Other users page.", what="accounts", lacks={"name": "Visitor"})],
             ["Open Settings, Accounts, Other users.", "Select Add account.", "Type Omar, choose Standard User and select Add.", "Select Remove next to Visitor.", "Confirm the removal."],
             "Removing an account also deletes that person's files on a real PC, so check the name first."),
        task("Your turn: a new PIN", "<p>Riley's PIN, 2580, was written on a sticky note. Change it to the practice PIN <strong>7391</strong>. Also make sure Windows asks you to sign in <strong>every time</strong> you have been away.</p>",
             {"set": {"lock_away": "never"}}, [("pin_set", {"pin": "7391"}), ("set", {"key": "lock_away", "value": "every"})],
             [check("is", "The PIN is now 7391", "Open Sign-in options and choose Change PIN.", what="pin", is_="7391"),
              check("is", "Windows asks you to sign in every time", "Look under Additional settings on the Sign-in options page.", what="set.lock_away", is_="every")],
             ["Open Settings, Accounts, Sign-in options.", "Select Change PIN.", "Type 7391 twice and select OK.", "Under Additional settings, choose Every time."],
             "Both jobs are on the same page."),
        learn("What you know now", "<p>You can give each person the right door key. Delete the sticky note too!</p>",
              remember=["One person, one account.", "Administrator only for the people who need it.", "PINs are secret and never written on the PC."]),
    ),
    lesson("windows-update", "Windows Update", "Check for updates, install them and pick a sensible time to restart.",
        learn("Why updates matter", "<p>You met updates in Section 1. Many of them close holes that attackers could use, so an out-of-date PC is easier to harm.</p><!--term-->"
              "<p><strong>Windows Update</strong> fetches them. Most arrive by themselves, but you should still check now and then.</p>",
              terms=[term("Windows Update", "The part of Settings that fetches fixes and improvements.")],
              image=pic("update-steps.svg", "Check, download and install, restart, then up to date.")),
        learn("Check, install, restart", "<p>Open <strong>Settings</strong>, then <strong>Windows Update</strong>.</p>"
              + steps("Select <strong>Check for updates</strong>.", "Select <strong>Download &amp; install</strong> if updates are ready.", "If it says a restart is needed, save your work and select <strong>Restart now</strong>.")
              + "<p>Your PC may word the buttons a little differently.</p>",
              cheat=cheat(("Settings > Windows Update", "Check for and install updates"))),
        learn("Choose a quiet time", "<p>A restart in the middle of ticket sales is no fun. <strong>Active hours</strong> tell Windows when you are busy, so it does not restart on its own then.</p><!--term-->"
              "<p>Find it under <strong>Advanced options</strong>. You can also <strong>pause updates</strong> for a short while, but do not leave them paused for good.</p>",
              terms=[term("Active hours", "The times when Windows should not restart by itself.")],
              cheat=cheat(("Windows Update > Advanced options", "Set active hours"), ("Pause updates", "Holds updates for a short while"))),
        learn("Try it: look at Windows Update", "<p>Explore the page before doing the job for real.</p>"
              + steps("Open <strong>Settings</strong>, then <strong>Windows Update</strong>.", "Check for updates.", "Open <strong>Update history</strong> and <strong>Advanced options</strong>."),
              win={}),
        quiz("An update says a restart is needed, and a queue of customers is waiting. What should you do?",
             ["Serve them, then restart at a quiet moment", "Restart at once while customers are waiting", "Pause updates and never turn them back on", "Pull out the power cable to stop the update"],
             "Waiting a short while is fine. Forgetting it, or cutting the power during an update, is not."),
        task("Fix it: updates left paused", "<p>Someone paused updates weeks ago. Turn them back on, install what is waiting, restart and sign in again.</p>",
             {"state": {"upd": {"paused": 5}}},
             [("update_resume", {}), ("update_check", {}), ("update_install", {}), ("restart", {}), ("unlock", {}), ("signin", {"pin": "2580"})],
             [check("is", "Updates are no longer paused", "Open Windows Update and resume them.", what="upd.paused", is_=0),
              check("is", "The security update is installed", "Check, install, then restart to finish it.", what="upd.list[name=%s].state" % SECURITY_UPDATE, is_="installed"),
              check("is", "You are signed in again", "After the restart, open the lock screen and type your PIN.", what="power", is_="on", given=True)],
             ["Open Settings, Windows Update.", "Select Resume updates.", "Select Check for updates.", "Select Download & install.", "Select Restart now.", "Sign in with 2580."],
             "The button on the page changes as you go. Keep following it."),
        task("Your turn: protect the busy hours", "<p>Tickets sell from early morning to late afternoon. Stop Windows restarting then: set the active hours yourself, using the <strong>manual</strong> choice.</p>",
             {}, [("set", {"key": "update_hours", "value": "manual"})],
             [check("is", "Active hours are set manually", "Look under Advanced options in Windows Update.", what="set.update_hours", is_="manual")],
             ["Open Settings, Windows Update.", "Select Advanced options.", "Choose Set manually under Active hours."], "The choice sits one page deeper than the update button."),
        learn("What you know now", "<p>The PC can stay patched without spoiling the busiest part of the day.</p>",
              remember=["Updates fix security holes.", "Restart to finish them.", "Use active hours, and do not stay paused."]),
    ),
    lesson("windows-security", "Windows Security", "Keep protection switched on, run a scan and deal with what it finds.",
        learn("The guard on duty", "<p><strong>Windows Security</strong> is an app that comes with Windows. It watches for harmful software. If your PC has another antivirus program, the screens can look different.</p><!--term--><!--term-->"
              + table(["Area", "What it does"], ["Virus &amp; threat protection", "Scans files for harmful software"], ["Firewall &amp; network protection", "Blocks unwanted network connections"], ["App &amp; browser control", "SmartScreen warns about risky sites and downloads"]),
              terms=[term("Virus", "Harmful software that spreads or does damage."), term("Firewall", "A guard between your PC and the network.")],
              image=pic("security-areas.svg", "Virus protection, firewall and SmartScreen each guard the PC in a different way.")),
        learn("Keep the guards awake", "<p><strong>Real-time protection</strong> checks files as you use them. It should be on, and so should the firewall and SmartScreen.</p><!--term-->"
              "<p>If something tells you to switch protection off so that it can install, treat that as a warning and stop.</p>",
              terms=[term("Real-time protection", "Checking files the moment you use them.")]),
        learn("Scans", "<!--term--><p>A <strong>scan</strong> looks through the PC for trouble.</p>"
              + table(["Scan", "What it looks at"], ["Quick scan", "Places where threats often hide"], ["Full scan", "Every file, so it takes much longer"], ["Offline scan", "Restarts first, for stubborn threats"])
              + "<p>Choose full or offline from <strong>Scan options</strong>. If a threat is listed, remove it.</p>",
              terms=[term("Scan", "A search of the PC for harmful software.")],
              cheat=cheat(("Quick scan", "A fast check of likely places"), ("Full scan", "Checks everything"), ("Offline scan", "Restarts, then scans"))),
        learn("Try it: run a quick scan", "<p>Have a look around.</p>"
              + steps("Open <strong>Start</strong> and type <strong>security</strong>.", "Open <strong>Windows Security</strong>.", "Select <strong>Virus &amp; threat protection</strong>, then <strong>Quick scan</strong>."),
              win={}),
        quiz("A scan is running slowly and you want to be sure that every file is checked. Which scan is that?",
             ["A full scan, even though it takes longer", "A quick scan, since it is the fastest one", "A firewall scan of the network you use", "A SmartScreen scan of your web history"],
             "A full scan checks every file. A quick scan looks only in likely places."),
        task("Fix it: the guards are off", "<p>Somebody installed a \"free codec pack\" and switched the protection off. Put it right.</p>"
             + steps("Turn on <strong>real-time protection</strong>, the <strong>firewall</strong> and <strong>SmartScreen</strong>.", "Run a <strong>full scan</strong>.", "<strong>Remove</strong> what it finds."),
             INFECTED,
             [("set", {"key": "realtime", "value": True}), ("set", {"key": "firewall", "value": True}), ("set", {"key": "smartscreen", "value": True}), ("scan", {"kind": "full"}), ("threat_remove", {"name": THREAT})],
             [check("is", "Real-time protection is on", "Open the virus page in Windows Security and turn it on.", what="set.realtime", is_=True),
              check("is", "The firewall is on", "Open the firewall page in Windows Security.", what="set.firewall", is_=True),
              check("is", "SmartScreen is on", "Open App & browser control.", what="set.smartscreen", is_=True),
              check("did", "You ran a full scan", "Use Scan options, choose Full scan and select Scan now.", act="scan", args={"kind": "full"}),
              check("is", "The unwanted app has been removed", "After the scan, select Remove next to the threat.", what="sec.quarantined", has=THREAT)],
             ["Open Windows Security.", "Turn on each protection that is marked.", "Open Virus & threat protection.", "Select Scan options, choose Full scan and select Scan now.", "Select Remove next to the threat."],
             "The home page of Windows Security marks what is wrong."),
        learn("What you know now", "<p>You can check the guards and act on a warning. Tell an adult if a threat keeps coming back.</p>",
              remember=["Keep protection, firewall and SmartScreen on.", "Quick scan for a check, full scan to be sure.", "Never switch protection off to install something."]),
    ),
    lesson("app-permissions", "App Permissions", "Decide which apps may use the camera, microphone and your location.",
        learn("Privacy is a choice", "<p>Some apps ask to use your <strong>camera</strong>, <strong>microphone</strong> or <strong>location</strong>. A <strong>permission</strong> is your yes or no.</p><!--term-->"
              "<p>Allow what an app truly needs. A video call needs a microphone. A calculator does not.</p>",
              terms=[term("Permission", "Your yes or no to an app using part of the PC.")],
              image=pic("permission-switches.svg", "Switches for camera, microphone and location show which are allowed.")),
        learn("Where the switches are", "<p>Open <strong>Settings</strong>, then <strong>Privacy &amp; security</strong>. Under <strong>App permissions</strong> choose <strong>Camera</strong>, <strong>Microphone</strong> or <strong>Location</strong>.</p>"
              + bullets("The <strong>top switch</strong> turns it off for every app.", "The switches <strong>below</strong> choose app by app.")
              + "<p>Real PCs have a separate switch for desktop apps too.</p>",
              cheat=cheat(("Settings > Privacy & security", "Camera, Microphone and Location switches"))),
        learn("Try it: look at permissions", "<p>Turn things off and on, and see what happens.</p>"
              + steps("Open <strong>Privacy &amp; security</strong>, then <strong>Camera</strong>.", "Turn the top switch off and look at the app switches.", "Turn it back on.", "Visit <strong>Location</strong> too."),
              win={}),
        quiz("A poster maker app asks to use your microphone. What is a sensible first step?",
             ["Say no unless you can see why it needs it", "Say yes, because every app should have it", "Turn off the firewall so it can use it", "Type your PIN into the app to check it"],
             "Permission should match the job. You can always allow it later."),
        task("Your turn: tidy the permissions", "<p>Noor's rules for the desk:</p>"
             + steps("Nobody uses the camera: turn <strong>camera access</strong> off for the whole PC.", "The <strong>Snipping Tool</strong> does not need the microphone. Noor still takes video calls in the <strong>Browser</strong>, so keep that one.", "Do not let the <strong>Browser</strong> use your <strong>location</strong>."),
             {}, [("perm", {"what": "camera", "on": False}), ("perm", {"what": "microphone", "app": "snip", "on": False}), ("perm", {"what": "location", "app": "browser", "on": False})],
             [check("is", "Camera access is off", "Use the top switch on the Camera page.", what="perm.camera.on", is_=False),
              check("is", "Snipping Tool cannot use the microphone", "Change only that app's switch on the Microphone page.", what="perm.microphone.apps.snip", is_=False),
              check("is", "The Browser can still use the microphone", "Turn the Browser's microphone switch, and the top switch, back on.", what="perm.microphone.apps.browser", is_=True, given=True),
              check("is", "Microphone access is still on", "Leave the top microphone switch on.", what="perm.microphone.on", is_=True, given=True),
              check("is", "The Browser cannot use your location", "Turn off the Browser's switch on the Location page.", what="perm.location.apps.browser", is_=False)],
             ["Open Settings, Privacy & security, Camera.", "Turn Camera access off.", "Open Microphone and turn Snipping Tool off.", "Open Location and turn Browser off."],
             "One rule needs the top switch. The others need app switches."),
        learn("What you know now", "<p>You are the one who decides what apps can see and hear.</p>",
              remember=["Privacy & security holds the switches.", "Allow only what the job needs.", "Check permissions now and then."]),
    ),
    lesson("spot-a-scam", "Spot a Scam", "Notice the warning signs in emails and web pages, and act safely.",
        learn("Tricks, not magic", "<p>A <strong>scam</strong> tries to trick you out of money or secrets. <strong>Phishing</strong> is a scam that pretends to be someone you trust.</p><!--term--><!--term-->"
              + bullets("It says <strong>hurry</strong> or something bad will happen.", "The address is almost right, such as a zero where an o should be.", "It asks for a password, PIN or bank details.", "It offers a prize, or a problem, that you never expected."),
              terms=[term("Scam", "A trick to get your money or secrets."), term("Phishing", "A fake message that pretends to be trusted.")],
              image=pic("scam-clues.svg", "A fake pay office email with four warning signs: hurry, an odd address, a password request and a surprise link."),
              cheat=cheat(("Hover over a link", "Shows the real address before you open it"))),
        learn("What to do", steps("Do not click the link or open the attachment.", "Do not reply, and never give a password or PIN.", "Check another way, for example ask Noor in person.", "<strong>Report</strong> it, or delete it.")
              + "<p>Web pages can scam you too. A page that shouts that your PC has a virus and gives a phone number is fake. Do not call. Close it. Never let a stranger control your PC.</p>"
              "<p>Clicked by mistake? Tell a trusted adult quickly. There is no shame in it.</p>",
              cheat=cheat(("Report phishing", "Moves a scam out of your inbox"))),
        learn("Try it: read the clues", "<p>Practise on the pretend Mail app. It is safe to look.</p>"
              + steps("Open <strong>Mail</strong>.", "Open the email from <strong>Moonlight Pay Office</strong>.", "Read the sender's address carefully.", "Point at the link, or tap once, to see where it really goes."),
              win={}),
        quiz("An email says your account closes in one hour unless you type your password on a linked page. What is the best move?",
             ["Leave the link and check with a trusted adult", "Click quickly before the hour runs out", "Reply with your password to save some time", "Forward it to all of your friends to warn them"],
             "The hurry and the password request are warning signs. Check another way."),
        task("Your turn: clean the inbox", "<p>Some of these emails are real and some are scams. <strong>Report phishing</strong> for each scam. Keep the real emails from your team.</p>",
             {"state": {"mail": MAILS}},
             [("mail_report", {"id": "m4"}), ("mail_report", {"id": "m5"})],
             [check("is", "The fake pay email is reported", "Check the sender address of each email that asks for something urgent.", what="mail[id=m4].state", is_="reported"),
              check("is", "The fake prize email is reported", "A surprise prize that wants your details is a warning sign.", what="mail[id=m5].state", is_="reported"),
              check("is", "Noor's email is still in the inbox", "Noor's email is real. Press Start again and keep it.", what="mail[id=m1].state", is_="in", given=True),
              check("is", "Omar's email is still in the inbox", "Omar's email is real. Press Start again and keep it.", what="mail[id=m2].state", is_="in", given=True)],
             ["Open Mail.", "Open the Lucky Prize Team email.", "Select Report phishing.", "Open the Moonlight Pay Office email.", "Select Report phishing."],
             "Look at the address after the @ sign and ask what each email wants from you."),
        task("Your turn: a frightening page", "<p>A page has popped up saying the PC has a virus. Deal with it the safe way: close the browser, then run a <strong>quick scan</strong> to put everyone's mind at rest.</p>",
             {"open": [["browser", {"page": "pc-alert.example"}]]},
             [("close", {"app": "browser"}), ("scan", {"kind": "quick"})],
             [check("closed", "The scary page is closed", "Do not call the number. Close the window.", app="browser"),
              check("did", "You ran a quick scan", "Open Windows Security and go to virus protection.", act="scan", args={"kind": "quick"})],
             ["Select Close this page.", "Open Windows Security.", "Open Virus & threat protection.", "Select Quick scan."],
             "The warning is only a web page. Real checks happen in Windows Security."),
        learn("What you know now", "<p>Slow down, look at the address and ask someone you trust.</p>",
              remember=["Hurry plus a request for secrets means stop.", "Never type a password from an email link.", "Never call a number from a pop-up."]),
    ),
    lesson("windows-section-9-quiz-and-project", "Section 9 Quiz and Project", "Check what you know, then make the front desk safe.",
        quiz("Which account type should most people use day to day?", ["Standard User", "Administrator", "Guest of Riley", "Shared Owner"], "A standard account can do everyday jobs with less risk."),
        quiz("What do active hours do?",
             ["Stop Windows restarting while you are busy", "Make the PC run faster during the day", "Block every email until the evening", "Turn the camera off after six o'clock"],
             "They protect your busy time from automatic restarts."),
        quiz("Which part of Windows Security guards against unwanted network connections?",
             ["The firewall", "The scan history", "The text size", "The clipboard"], "The firewall stands between your PC and the network."),
        quiz("A calculator app wants your location. What is the sensible answer?",
             ["No, because it does not need it for sums", "Yes, because all apps need to know this", "Yes, but only if you turn off the firewall", "No, and then delete your Windows account"],
             "Give permissions that fit the job."),
        quiz("Which of these is the clearest sign of a phishing email?",
             ["It demands your password right away", "It comes from a colleague about the rota", "It has a short and friendly greeting", "It was sent during normal working hours"],
             "Real teams do not ask for your password."),
        quiz("Your friend asks for your PIN to check a film time. What do you say?",
             ["No, but I will look it up for you", "Yes, if you promise not to tell anyone", "Yes, because friends can be trusted", "Only if you write it down somewhere safe"],
             "A PIN is yours alone. Helping them is better than sharing it."),
        task("Project: safety check before the show", "<p>Noor wants a safety check done before tonight.</p>"
             + steps("Turn on <strong>real-time protection</strong> and <strong>SmartScreen</strong>, then run a <strong>quick scan</strong> and remove any threat.", "Report the scam email.", "Turn <strong>location</strong> off for the whole PC.", "Change the <strong>Visitor</strong> account from Administrator to <strong>Standard User</strong>.", "<strong>Lock</strong> the PC when you finish."),
             {"files": INFECTED["files"], "set": {"realtime": False, "smartscreen": False}, "state": {"apps": {"free-codec-pack": {"on": True}}, "accounts": PEOPLE}},
             [("set", {"key": "realtime", "value": True}), ("set", {"key": "smartscreen", "value": True}), ("scan", {"kind": "quick"}), ("threat_remove", {"name": THREAT}),
              ("mail_report", {"id": "m4"}), ("perm", {"what": "location", "on": False}), ("account_kind", {"name": "Visitor", "kind": "standard"}), ("lock", {})],
             [check("is", "Real-time protection is on", "Check the virus page of Windows Security.", what="set.realtime", is_=True),
              check("is", "SmartScreen is on", "Check App & browser control.", what="set.smartscreen", is_=True),
              check("is", "The threat has been removed", "Scan first, then remove what is listed.", what="sec.quarantined", has=THREAT),
              check("is", "The scam email is reported", "Open Mail and look for the email that asks for a password.", what="mail[id=m4].state", is_="reported"),
              check("is", "Location is off for the PC", "Use the top switch on the Location page.", what="perm.location.on", is_=False),
              check("is", "Visitor is a Standard User", "Change the account type on the Other users page.", what="accounts[name=Visitor].kind", is_="standard"),
              check("is", "The PC is locked", "Finish with Win + L.", what="power", is_="lock")],
             ["Open Windows Security and turn the two protections on.", "Run a quick scan and remove the threat.", "Open Mail and report the pay office email.", "Open Privacy & security, Location and turn the top switch off.",
              "Open Accounts, Other users and change Visitor to Standard User.", "Press Win + L."],
             "Work down the list, and leave locking to the very end.", project=True),
        learn("Section 9 done", "<p>You are now the cinema's safety helper. Next, you will learn what to do when something goes wrong.</p>",
              remember=["Right account, secret PIN.", "Updates and protection on.", "Stop and check before you click."]),
    ),
]
if __name__ == "__main__":
    write(9, L)
