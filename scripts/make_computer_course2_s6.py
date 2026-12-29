"""Computer Essentials Intermediate, Section 6: Home Network and Privacy. See computer_course2_lib.py."""
from computer_course2_lib import *

# The pictures of this section (images/computer-course-2/) are drawn by computer_diagrams2_s6.py.


def match(boxes, cards):
    """A sorting board. boxes: (id, label). cards: (id, label, box, why)."""
    return {"lab": "match", "boxes": [{"id": i, "label": t} for i, t in boxes],
            "cards": [{"id": i, "label": t, "box": b, "why": w} for i, t, b, w in cards]}


def puts(win):
    return [("put", {"card": c["id"], "box": c["box"]}) for c in win["cards"]]


def sorted_(fail):
    return [check("is", "Every card is in the right box", fail, what="done", is_=True)]


def is_(what, value, label, fail):
    return check("is", label, fail, what="v." + what, is_=value)


# ---------------------------------------------------------------- 1. How a home network works
BOXES_M = match([("modem", "Modem"), ("router", "Router"), ("device", "Your device")],
                [("line", "Links to the internet provider", "modem", "The modem is the box that talks to your provider."),
                 ("share", "Shares one link with many things", "router", "The router passes the connection on to everything at home."),
                 ("air", "Sends out the Wi-Fi signal", "router", "In this two box home, the router makes the Wi-Fi."),
                 ("page", "Shows you the web page", "device", "Your laptop or phone puts the page on its screen."),
                 ("print", "A printer that joins the Wi-Fi", "device", "A printer on the network is one of the devices.")])

BOXES_B = match([("low", "Try 2.4 GHz"), ("high", "Try 5 GHz")],
                [("far", "Weak signal in a far room", "low", "2.4 GHz reaches further."),
                 ("walls", "Several walls in the way", "low", "2.4 GHz gets through walls better."),
                 ("near", "Big download beside the router", "high", "5 GHz is faster when you are close."),
                 ("busy", "Same room, 2.4 GHz is crowded", "high", "5 GHz is usually less crowded.")])

how = lesson("how-a-home-network-works", "How a Home Network Works", "Meet the modem, the router and the two Wi-Fi bands.",
    learn("What a network is", "<p>A <strong>network</strong> is a group of devices that are joined so that they can pass information to each "
          "other. At home that may be a laptop, a phone, a printer and a television.</p><!--term-->"
          "<p>Tess looks after the PCs at Green Lane Community Garden. Ivan, who gardens there too, has asked how the internet gets to a laptop "
          "at home. The answer starts with two boxes.</p>",
          terms=[term("Network", "Devices that are joined so that they can pass information to each other.")]),
    learn("Modem and router", "<p>A <strong>modem</strong> connects your home to your <strong>internet provider</strong>, the company you get "
          "the internet from. A <strong>router</strong> shares that connection with your devices, by cable or by <strong>Wi-Fi</strong>, which "
          "is a link made by radio.</p><!--term--><!--term-->"
          "<p>Some homes have two separate boxes. Many have one box that does both jobs, and people often call it the router.</p>",
          terms=[term("Modem", "The box, or part of a box, that links your home to the internet provider."),
                 term("Router", "The box that shares the connection with the devices in your home.")],
          image=pic("home-network.svg", "The internet connects to a modem, then a router, which links to a laptop, a phone and a printer.")),
    task("Your turn: who does what?", "<p>Picture a home with two separate boxes. On the sorting board, click, or tap, a card, then tap the box "
         "where it belongs.</p>", BOXES_M, puts(BOXES_M), sorted_("Place the cards that are left. A wrong box tells you why."),
         ["Put the internet provider card in Modem.", "Put the sharing card in Router.", "Put the Wi-Fi signal card in Router.",
          "Put the web page card in Your device.", "Put the printer card in Your device."],
         "The modem faces outwards. The router faces your home."),
    learn("Two main bands", "<p>Wi-Fi uses ranges of radio called <strong>bands</strong>. <strong>2.4 GHz</strong> reaches further and passes "
          "through walls better, but it is slower and more crowded. <strong>5 GHz</strong> is faster and less crowded, but it does not reach "
          "as far.</p><!--term-->"
          "<p>Some routers show each band as its own network name. Newer equipment may also have <strong>6 GHz</strong>, which has the shortest "
          "range of all. The router and your device must both support it.</p>",
          terms=[term("Band", "A range of radio that Wi-Fi uses, such as 2.4 GHz or 5 GHz.")],
          image=pic("wifi-bands.svg", "A router with a wide ring for 2.4 GHz that reaches far and a small ring for 5 GHz that is faster.")),
    task("Your turn: which band would you try?", "<p>Each card is a moment at home. Choose the band that is more likely to help.</p>",
         BOXES_B, puts(BOXES_B), sorted_("Think about distance first, then speed."),
         ["Put the far room card in Try 2.4 GHz.", "Put the walls card in Try 2.4 GHz.", "Put the big download card in Try 5 GHz.",
          "Put the crowded card in Try 5 GHz."],
         "Far away or behind walls: the lower number. Close by: the higher one."),
    learn("Each device has an address", "<p>Every device on a network has a number called an <strong>IP address</strong>, so that information "
          "reaches the right one. A home address does the same job for letters.</p><!--term-->"
          "<p>To see your PC's address, open <strong>Settings</strong>, then <strong>Network &amp; internet</strong>. Choose <strong>Wi-Fi"
          "</strong> and your network, or <strong>Ethernet</strong> if you use a cable. Look for <strong>IPv4 address</strong>.</p>",
          terms=[term("IP address", "A number that shows where on a network a device is.")]),
    quiz("Which box links your home to your internet provider?",
         ["The modem, which may be built into the router", "The printer, which joins the home network", "The laptop, which shows you web pages",
          "The phone, which you carry from room to room"],
         "The modem makes the link to the provider. In many homes it sits in the same box as the router."),
    quiz("The Wi-Fi is weak at the far end of the house. Which band is more likely to reach?",
         ["2.4 GHz, because it travels further", "5 GHz, because it is the faster one", "6 GHz, because it is the newest one",
          "Any of them, because all reach the same"],
         "The lower band reaches further and passes walls better, though it is slower."),
    learn("What you know now", "<p>You can picture the path from the internet to your screen: provider, modem, router, device. You also know "
          "why one band suits a far room and another suits a big download close to the router, and where Windows shows your PC's address.</p>",
          remember=["A modem links you to the provider.", "A router shares the link with your devices.",
                    "2.4 GHz reaches further. 5 GHz is faster."]),
)

# ---------------------------------------------------------------- 2. Secure your Wi-Fi
ROUTER = {
    "lab": "tool", "look": "web", "address": "router.example", "title": "Garden Home Router", "icon": "router",
    "vars": {"admin": False, "security": "WEP", "fw": "old", "version": "1.0", "guestpw": False, "guest": False, "remote": True, "wps": True},
    "start": "status",
    "pages": {
        "status": {"title": "Status", "nav": "Status", "body": [
            {"facts": [["Wi-Fi security", "{security}"], ["Firmware version", "{version}"]]},
            {"note": "Choose a page from the list to change a setting."}]},
        "admin": {"title": "Admin password", "nav": "Admin password", "body": [
            {"p": "This protects the router's own settings. It is not the Wi-Fi password."},
            {"warn": "The router still uses the password it came with.", "when": {"admin": False}},
            {"note": "A new admin password is saved.", "when": {"admin": True}},
            {"input": "New admin password (make one up)", "var": "adminnew", "hide": True, "cases": [
                {"if": {"to": {"len": 12}}, "set": {"admin": True}, "say": "Saved."},
                {"no": "Too short. Use at least 12 characters, for example a few words joined up."}]}]},
        "wifi": {"title": "Wi-Fi security", "nav": "Wi-Fi security", "body": [
            {"choice": "Security type", "var": "security", "options": [["WEP", "WEP"], ["WPA", "WPA"], ["WPA2 Personal", "WPA2 Personal"], ["WPA3 Personal", "WPA3 Personal"]],
             "cases": [{"if": {"to": {"in": ["WEP", "WPA"]}}, "no": "WEP and WPA are out of date and weak. Choose a newer type."}]}]},
        "fw": {"title": "Firmware", "nav": "Firmware", "body": [
            {"facts": [["Version", "{version}"]]},
            {"warn": "An update is waiting: version 1.4.", "when": {"fw": "old"}},
            {"note": "The router is up to date.", "when": {"fw": "new"}},
            {"button": "update", "label": "Update firmware", "primary": True}]},
        "guest": {"title": "Guest network", "nav": "Guest network", "body": [
            {"input": "Guest password (make one up)", "var": "guestnew", "hide": True, "cases": [
                {"if": {"to": {"len": 12}}, "set": {"guestpw": True}, "say": "Saved."},
                {"no": "Too short. Use at least 12 characters."}]},
            {"switch": "Guest network", "var": "guest", "sub": "A separate Wi-Fi for visitors", "cases": [
                {"if": {"to": True, "guestpw": False}, "no": "Save a guest password first, so that the guest network is not left open."}]}]},
        "more": {"title": "Advanced", "nav": "Advanced", "body": [
            {"switch": "Remote management", "var": "remote", "sub": "Change settings from outside your home"},
            {"switch": "WPS", "var": "wps", "sub": "Join without typing the password"}]},
    },
    "buttons": {"update": [{"if": {"fw": "old"}, "set": {"fw": "new", "version": "1.4"}, "say": "Firmware updated.", "busy": "Updating..."},
                           {"no": "There is nothing new to install."}]},
}
ROUTER["vars"].update({"adminnew": "", "guestnew": ""})

wifi_safe = lesson("secure-your-wi-fi", "Secure Your Wi-Fi", "Change the settings on a router that keep strangers out.",
    learn("The router's own page", "<p>A router has a <strong>settings page</strong> that you open in a web browser on your home network. The "
          "label on the router, or its manual, often tells you the address and how to sign in. Names on the page differ from one maker to "
          "another.</p>"
          "<p>If the router is not yours, ask the person who looks after it. Sign out of the page when you have finished.</p>"),
    learn("Two different passwords", "<p>The <strong>Wi-Fi password</strong> lets a device join the network. The <strong>admin password</strong> "
          "opens the router's settings. Change both from the ones it came with, and make them different.</p><!--term--><!--term-->"
          "<p>You can change the network name too. Keep your own name, your address and the router's brand out of it, because people nearby "
          "can see it.</p>",
          terms=[term("Admin password", "The password that opens the router's settings."),
                 term("Wi-Fi password", "The password that lets a device join your network.")]),
    learn("Choose strong security", "<p><strong>Encryption</strong> scrambles what travels over your Wi-Fi so that others cannot read it. Choose "
          "<strong>WPA3 Personal</strong>. If it is not offered, choose <strong>WPA2 Personal</strong>.</p><!--term-->"
          "<p><strong>WPA</strong> and <strong>WEP</strong> are out of date. If your router offers nothing newer, look for an update. If there "
          "is still no WPA2 or WPA3, think about replacing the router.</p>",
          terms=[term("WPA3", "The newest of these ways to protect Wi-Fi. WPA2 is the next best.")]),
    learn("Updates and extra switches", "<p><strong>Firmware</strong> is the software built into the router. Updates fix faults, including safety "
          "faults. Some providers update their routers for you, so ask.</p><!--term-->"
          "<p>Turn off <strong>remote management</strong>, which lets settings be changed from outside your home. Turn off <strong>WPS</strong>, "
          "a shortcut for joining, and <strong>UPnP</strong>, which lets devices open ways in by themselves. Without UPnP some games or devices "
          "may need extra set up. Leave the router's <strong>firewall</strong> on.</p>",
          terms=[term("Firmware", "Software built into a device such as a router.")]),
    learn("A network for visitors", "<p>Many routers can make a <strong>guest network</strong>. It has its own name and password, separate from "
          "your main one.</p><!--term-->"
          "<p>Visitors can use the internet without ever learning your main password, and they cannot reach your own devices. That also helps "
          "if a visitor's phone has something nasty on it.</p>",
          terms=[term("Guest network", "A second Wi-Fi for visitors that keeps them away from your own devices.")],
          image=pic("guest-network.svg", "A router with two separate Wi-Fi networks, one for home devices and one for visitors.")),
    task("Your turn: lock down Ivan's router", warn("On a real router, write down the old settings first. If you change the Wi-Fi name or password, "
         "every device has to join again.")
         + "<p>This is a made up router page. Do not type a real password. Open <strong>Admin password</strong>, type a new one of 12 or more "
         "characters and press <strong>Save</strong>. On <strong>Wi-Fi security</strong>, choose <strong>WPA3 Personal</strong>. On <strong>"
         "Firmware</strong>, press <strong>Update firmware</strong>. On <strong>Guest network</strong>, type a different password, press "
         "<strong>Save</strong>, then switch on <strong>Guest network</strong>. On <strong>Advanced</strong>, switch off <strong>Remote "
         "management</strong> and <strong>WPS</strong>.</p>",
         ROUTER,
         [("go", {"page": "admin"}), ("type", {"var": "adminnew", "text": "Robin-Trowel-Cloud"}), ("go", {"page": "wifi"}),
          ("choose", {"var": "security", "to": "WPA3 Personal"}), ("go", {"page": "fw"}), ("press", {"id": "update"}), ("go", {"page": "guest"}),
          ("type", {"var": "guestnew", "text": "Visitor-Kettle-Moss"}), ("turn", {"var": "guest", "on": True}), ("go", {"page": "more"}),
          ("turn", {"var": "remote", "on": False}), ("turn", {"var": "wps", "on": False})],
         [is_("admin", True, "The admin password is changed", "On Admin password, type at least 12 characters and press Save."),
          is_("security", "WPA3 Personal", "The Wi-Fi uses WPA3 Personal", "This router offers WPA3. Choose it on Wi-Fi security."),
          is_("fw", "new", "The firmware is up to date", "Open Firmware and press Update firmware."),
          is_("guest", True, "Visitors have their own network", "Save a guest password, then switch Guest network on."),
          is_("remote", False, "Remote management is off", "On Advanced, switch Remote management off."),
          is_("wps", False, "WPS is off", "On Advanced, switch WPS off.")],
         ["Choose Admin password, type 12 or more characters and press Save.", "Choose Wi-Fi security, then WPA3 Personal.",
          "Choose Firmware, then Update firmware.", "Choose Guest network, type a password and press Save.", "Switch Guest network on.",
          "Choose Advanced and switch Remote management off.", "Switch WPS off."],
         "Work down the list of pages one at a time."),
    fill("Complete the safety notes.",
         ["The [[admin]] password opens the router's settings.", "Visitors should join the [[guest]] network.",
          "Router software is called [[firmware]]."],
         ["public", "printer", "modem"],
         "Admin for settings, guest for visitors, firmware for the router's software."),
    quiz("A router offers WEP, WPA, WPA2 and WPA3. Which should you choose?",
         ["WPA3, the newest and strongest of these", "WEP, because it has been around longest", "WPA, because older devices know it well",
          "None, so that joining is quicker for all"],
         "WPA3 comes first and WPA2 second. WEP and WPA are out of date."),
    learn("What you know now", "<p>You know where router settings live and which ones matter most: two new passwords, strong security, up to date "
          "firmware, extra features off and a guest network for visitors. On a real router, note the old settings before you change them.</p>",
          remember=["Change the admin and Wi-Fi passwords.", "Use WPA3, or else WPA2.", "Update the firmware.",
                    "Give visitors the guest network."]),
)

# ---------------------------------------------------------------- 3. Share files and printers
BOXES_P = match([("priv", "Private"), ("pub", "Public")],
                [("home", "Your own home network", "priv", "You know the people and devices on it, so sharing can be allowed."),
                 ("cafe", "A café's free Wi-Fi", "pub", "Strangers are on it. Keep your PC hidden."),
                 ("hotel", "The Wi-Fi in a hotel", "pub", "You cannot know who else has joined."),
                 ("air", "Airport Wi-Fi", "pub", "A crowd of strangers may share it."),
                 ("noshare", "Home, but you never share", "pub", "If you do not need sharing, Public is a good choice.")])

SHARE = {
    "lab": "tool", "title": "Settings on Tess's PC", "icon": "gear",
    "vars": {"profile": "Public", "discovery": False, "fileshare": False, "protected": True, "person": "", "shared": False},
    "start": "network",
    "pages": {
        "network": {"title": "Home Wi-Fi", "nav": "Network", "body": [
            {"p": "Connected to Tess's own router at home."},
            {"choice": "Network profile type", "var": "profile", "options": [["Public", "Public network"], ["Private", "Private network"]]}]},
        "sharing": {"title": "Advanced sharing settings", "nav": "Advanced sharing", "body": [
            {"h": "Private networks"},
            {"switch": "Network discovery", "var": "discovery", "sub": "Lets other devices see this PC", "cases": [
                {"if": {"to": True, "profile": "Public"}, "no": "This network is still Public. Set it to Private first."}]},
            {"switch": "File and printer sharing", "var": "fileshare", "cases": [
                {"if": {"to": True, "profile": "Public"}, "no": "This network is still Public. Set it to Private first."}]},
            {"switch": "Password protected sharing", "var": "protected", "cases": [
                {"if": {"to": False}, "no": "Leave this on. Without it, people need no password to reach what you share."}]}]},
        "folder": {"title": "Seed lists folder: Give access to", "nav": "Seed lists folder", "body": [
            {"choice": "Who needs it?", "var": "person", "options": [["Everyone", "Everyone"], ["Ivan", "Ivan"]], "cases": [
                {"if": {"to": "Everyone"}, "no": "Everyone means all network users. Pick the one person who needs the folder."}]},
            {"facts": [["Name", "Ivan"], ["Permission", "Read"]], "when": {"person": "Ivan"}},
            {"button": "share", "label": "Share", "primary": True},
            {"note": "Seed lists is shared with Ivan, to read.", "when": {"shared": True}}]},
    },
    "buttons": {"share": [{"if": {"person": ""}, "no": "Choose who needs the folder first."},
                          {"if": {"fileshare": False}, "no": "File and printer sharing is off. Switch it on under Advanced sharing."},
                          {"set": {"shared": True}, "say": "Shared."}]},
}

share = lesson("share-files-and-printers", "Share Files and Printers", "Share with people you trust and stay hidden everywhere else.",
    learn("Private or Public?", "<p>Windows 11 gives every network a <strong>network profile</strong>. A network starts as <strong>Public</strong>, "
          "which hides your PC, so files and printers cannot be shared. Microsoft recommends this for most cases, even at home.</p><!--term-->"
          "<p><strong>Private</strong> lets other devices find your PC and share with it. Choose it only if you know and trust the people and "
          "devices on that network.</p>",
          terms=[term("Network profile", "A setting that says whether your PC should be hidden or can be found on a network.")],
          image=pic("public-private.svg", "A PC hidden from strangers on a public network, and found by trusted devices on a private one.")),
    task("Your turn: which profile?", "<p>On the sorting board, click, or tap, a card, then tap the box where it belongs.</p>",
         BOXES_P, puts(BOXES_P), sorted_("Ask whether you know everyone on that network, and whether you need to share."),
         ["Put your own home network card in Private.", "Put the café card in Public.", "Put the hotel card in Public.",
          "Put the airport card in Public.", "Put the never share card in Public."],
         "Strangers nearby, or no need to share: stay hidden."),
    learn("Turning sharing on", warn("Never switch a café, hotel or airport network to Private or turn sharing on there.")
          + "<p>At home, open <strong>Settings</strong>, <strong>Network &amp; internet</strong>, then your network, and set <strong>Network "
          "profile type</strong> to <strong>Private network</strong>. Then go to <strong>Advanced network settings</strong>, <strong>Advanced "
          "sharing settings</strong>, and under <strong>Private networks</strong> switch on <strong>Network discovery</strong> and <strong>File "
          "and printer sharing</strong>.</p><!--term-->",
          terms=[term("Network discovery", "The setting that lets a PC and other devices find each other.")]),
    learn("Share one folder with one person", "<p>Right-click the folder, then choose <strong>Show more options</strong>, <strong>Give access to"
          "</strong>, <strong>Specific people</strong>. Pick the person. A new name gets <strong>Read</strong> permission to begin with, so "
          "they can look but not change.</p><!--term-->"
          "<p>Avoid <strong>Everyone</strong>, which means all network users. Keep <strong>password protected sharing</strong> on. To stop "
          "sharing, choose <strong>Give access to</strong>, then <strong>Remove access</strong>.</p>",
          terms=[term("Permission", "What a person is allowed to do with a file or folder, such as read it.")]),
    task("Your turn: share the seed lists", "<p>Tess is at home and Ivan needs to read the <strong>Seed lists</strong> folder. Under <strong>Network"
         "</strong>, choose <strong>Private network</strong>. Under <strong>Advanced sharing</strong>, switch on <strong>Network discovery</strong> "
         "and <strong>File and printer sharing</strong>. Under <strong>Seed lists folder</strong>, choose <strong>Ivan</strong>, then press "
         "<strong>Share</strong>.</p>",
         SHARE,
         [("choose", {"var": "profile", "to": "Private"}), ("go", {"page": "sharing"}), ("turn", {"var": "discovery", "on": True}),
          ("turn", {"var": "fileshare", "on": True}), ("go", {"page": "folder"}), ("choose", {"var": "person", "to": "Ivan"}),
          ("press", {"id": "share"})],
         [is_("profile", "Private", "The home network is Private", "On Network, choose Private network."),
          is_("discovery", True, "Other devices can find the PC", "On Advanced sharing, switch Network discovery on."),
          is_("fileshare", True, "File and printer sharing is on", "Switch File and printer sharing on."),
          is_("shared", True, "The folder is shared with Ivan only", "On Seed lists folder, choose Ivan and press Share.")],
         ["Choose Private network.", "Choose Advanced sharing and switch on Network discovery.", "Switch on File and printer sharing.",
          "Choose Seed lists folder, then Ivan.", "Press Share."],
         "Profile first, then the switches, then the folder."),
    learn("Sharing a printer", "<p>On the PC joined to the printer, go to <strong>Settings</strong>, <strong>Bluetooth &amp; devices</strong>, "
          "<strong>Printers &amp; scanners</strong>. Choose the printer, <strong>Printer properties</strong>, <strong>Sharing</strong>, "
          "<strong>Change Sharing Options</strong>, tick <strong>Share this printer</strong> and press <strong>OK</strong>. This may need an "
          "administrator.</p>"
          "<p>On the other PC, use <strong>Add device</strong> in <strong>Printers &amp; scanners</strong>. The PC with the printer must be "
          "switched on.</p>"),
    learn("Nearby sharing", "<p>To send a file now and then, you may not need a shared folder. On both PCs, open <strong>Settings</strong>, "
          "<strong>System</strong>, <strong>Nearby sharing</strong> and switch it on. In File Explorer, select the file, choose <strong>Share"
          "</strong> and pick the other PC. The person there chooses <strong>Save</strong> or <strong>Save &amp; open</strong>.</p><!--term-->"
          "<p>If you can, choose your own devices only. With everyone nearby, people around you can see your PC's name.</p>",
          terms=[term("Nearby sharing", "A way to send files to a PC close to you without cables.")]),
    quiz("You are using a laptop on café Wi-Fi. What should the network profile be?",
         ["Public, so that the laptop stays hidden", "Private, so that downloads become faster", "Private, so that you can share with the café",
          "Either one, because the café keeps you safe"],
         "Public hides your PC from the strangers who share that network."),
    quiz("Ivan needs to read one of your folders at home. What is the safest way to share it?",
         ["Give access to Ivan only, with Read permission", "Give access to Everyone, with Read permission", "Turn off password protected sharing first",
          "Share the whole drive so that nothing is missed"],
         "Share the smallest amount with the fewest people."),
    learn("What you know now", "<p>You can choose between Public and Private, switch sharing on at home, give one person access to one folder, "
          "and find the settings for printers and Nearby sharing. When someone no longer needs a shared folder, go back and remove their access.</p>",
          remember=["Public hides your PC.", "Private is only for networks you trust.", "Share with named people, not Everyone."]),
)

# ---------------------------------------------------------------- 4. Child accounts
FAMILY = {
    "lab": "tool", "look": "web", "address": "account.microsoft.com/family", "title": "Family group (practice page)", "icon": "user",
    "vars": {"device": False, "school": "No limit", "weekend": "No limit", "web": False, "age": "18", "buy": False, "told": ""},
    "start": "group",
    "pages": {
        "group": {"title": "Your family", "nav": "Members", "body": [
            {"facts": [["Ivan", "Organiser"], ["Mina, age 9", "Member"]]},
            {"warn": "Mina has no device yet.", "when": {"device": False}},
            {"note": "Mina's laptop is added.", "when": {"device": True}},
            {"button": "add", "label": "Add Mina's laptop", "primary": True, "icon": "screen"}]},
        "time": {"title": "Screen time for Mina", "nav": "Screen time", "body": [
            {"choice": "School days", "var": "school", "options": [["No limit", "No limit"], ["1 hour", "1 hour"], ["5 hours", "5 hours"]],
             "cases": [{"if": {"device": False}, "no": "Screen time works after a device is added. Start on Members."}]},
            {"choice": "Weekends", "var": "weekend", "options": [["No limit", "No limit"], ["2 hours", "2 hours"], ["8 hours", "8 hours"]],
             "cases": [{"if": {"device": False}, "no": "Screen time works after a device is added. Start on Members."}]}]},
        "filters": {"title": "Content filters for Mina", "nav": "Content filters", "body": [
            {"switch": "Filter websites and searches", "var": "web"},
            {"choice": "Apps and games up to age", "var": "age", "options": [["3", "3"], ["9", "9"], ["18", "18"]]},
            {"switch": "Ask before buying", "var": "buy"}]},
        "talk": {"title": "Tell Mina", "nav": "Tell Mina", "body": [
            {"choice": "What will Ivan say?", "var": "told", "options": [
                ["secret", "Say nothing about it"],
                ["kind", "Here is what we set and why. Ask me if something is in the way."],
                ["threat", "I am watching everything you do, so behave."]],
             "cases": [{"if": {"to": "secret"}, "no": "Mina will find the limits and not know why. Explain them."},
                       {"if": {"to": "threat"}, "no": "That is frightening and not fair. Explain kindly and invite questions."}]}]},
    },
    "buttons": {"add": [{"if": {"device": True}, "no": "The laptop is already added."}, {"set": {"device": True}, "say": "Laptop added."}]},
}
AGREED = table(["What Ivan and Mina agreed", "Setting"], ["School days", "1 hour"], ["Weekends", "2 hours"], ["Websites and searches", "Filtered"],
               ["Apps and games", "Up to age 9"], ["Buying", "Ask first"])

child = lesson("child-accounts", "Child Accounts", "Set fair limits with Microsoft Family Safety and agree them together.",
    learn("An account of their own", "<p>When a child has their own account, limits can follow them without getting in an adult's way. "
          "<strong>Microsoft Family Safety</strong> puts accounts into a <strong>family group</strong>. A grown up sets it up by signing in "
          "at account.microsoft.com/family. There is a phone app too.</p><!--term-->"
          "<p>On a shared PC, a child is often added under <strong>Settings</strong>, <strong>Accounts</strong>. Keep the child's account a "
          "<strong>Standard user</strong>, which cannot make big changes to the PC.</p><!--term-->",
          terms=[term("Family group", "Linked accounts in which the adults in charge can set limits."),
                 term("Standard user", "An account that can use the PC but cannot make big changes to it.")]),
    learn("What can be set", "<p>The adults in charge are called <strong>organisers</strong>. They can set <strong>screen time</strong>, filter "
          "websites and searches, choose which apps and games are allowed, and control spending. Where activity reports are on, they can also "
          "see how devices have been used.</p><!--term-->"
          "<p>Screen time and filters work only after the child adds a device. Web filters need a supported browser with the child signed in, "
          "so other browsers can be blocked.</p>",
          terms=[term("Screen time", "How long a person may use a device.")]),
    learn("Agree the rules together", "<p>Rules work better when everyone has had a say. Sit down together and decide the times, the kinds of "
          "apps and what happens when more time is needed. Write it down and look at it again as the child grows.</p>"
          "<p>Is the account yours? You should be told what is set and why. You can ask for more time or ask before buying something, and you "
          "can say when a filter blocks a page you need for school.</p>",
          image=pic("family-rules.svg", "An adult and a child at a table agreeing a list of screen rules.")),
    task("Your turn: set up what was agreed", AGREED
         + "<p>This is a practice page. Under <strong>Members</strong>, press <strong>Add Mina's laptop</strong>. Then use <strong>Screen time"
         "</strong> and <strong>Content filters</strong> to match the table. Last, open <strong>Tell Mina</strong> and choose what Ivan should "
         "say.</p>",
         FAMILY,
         [("press", {"id": "add"}), ("go", {"page": "time"}), ("choose", {"var": "school", "to": "1 hour"}),
          ("choose", {"var": "weekend", "to": "2 hours"}), ("go", {"page": "filters"}), ("turn", {"var": "web", "on": True}),
          ("choose", {"var": "age", "to": "9"}), ("turn", {"var": "buy", "on": True}), ("go", {"page": "talk"}),
          ("choose", {"var": "told", "to": "kind"})],
         [is_("school", "1 hour", "School days match what was agreed", "Open Screen time and set School days."),
          is_("weekend", "2 hours", "Weekends match what was agreed", "Set Weekends to the time in the table."),
          is_("web", True, "Websites and searches are filtered", "On Content filters, switch the web filter on."),
          is_("age", "9", "Apps and games suit the age agreed", "Choose the age from the table."),
          is_("buy", True, "Buying needs a yes first", "Switch Ask before buying on."),
          is_("told", "kind", "Mina hears what is set and why", "Open Tell Mina and choose a fair, friendly message.")],
         ["Press Add Mina's laptop.", "Choose Screen time, then 1 hour for School days.", "Choose 2 hours for Weekends.",
          "Choose Content filters and switch on Filter websites and searches.", "Choose 9 for apps and games.", "Switch on Ask before buying.",
          "Choose Tell Mina, then the message that explains why."],
         "Check each line of the table against the page."),
    quiz("Ivan sets a screen time limit, but Mina has not added any device. What happens?",
         ["The limit does not work until a device is added", "The limit works on every device in the house", "The limit works only on the router's Wi-Fi",
          "The limit locks Ivan's own laptop straight away"],
         "Family Safety applies screen time to the child's own devices, so one must be added."),
    quiz("What is the best way to start using screen limits with a child?",
         ["Agree them together and explain the reasons", "Set them in secret and wait to be asked", "Copy the limits that an adult has",
          "Block everything and then open one app a week"],
         "People keep rules better when they understand them and can ask questions."),
    learn("What you know now", "<p>You know what a family group can do: limit time, filter sites, apps and games, and check spending. You also "
          "know that settings are no replacement for talking. A child should know what is set, why it is set and how to ask for a change.</p>",
          remember=["Give a child their own Standard account.", "Limits need the child's device to be added.", "Agree the rules together."]),
)

# ---------------------------------------------------------------- 5. What a VPN does
BOXES_V = match([("does", "A VPN usually does this"), ("not", "A VPN does not do this")],
                [("cafe", "Hide your traffic from the café's Wi-Fi owner", "does", "It usually hides what you send from the owner of the Wi-Fi."),
                 ("isp", "Hide your traffic from your internet provider", "does", "It usually hides the content from the provider too."),
                 ("anon", "Make you completely anonymous", "not", "The VPN company and the sites you sign in to can still know things."),
                 ("virus", "Remove malware from your PC", "not", "Malware already on the PC stays there."),
                 ("fake", "Stop you typing a password into a fake site", "not", "A fake site gets what you type, VPN or not.")])

vpn = lesson("what-a-vpn-does", "What a VPN Does", "Learn what a VPN can hide and what it cannot protect you from.",
    learn("A private route", "<p>A <strong>VPN</strong>, or virtual private network, sends your traffic in a scrambled form to a VPN company's "
          "computer first. From there it goes on to the website. <strong>Traffic</strong> means the information going to and from your device."
          "</p><!--term-->"
          "<p>People often picture it as a tunnel. The owner of the Wi-Fi, and your internet provider, usually cannot see what is inside.</p>",
          terms=[term("VPN", "A service that sends your traffic, scrambled, through another company's computer.")],
          image=pic("vpn-path.svg", "Data travels in a tunnel from a laptop past the Wi-Fi owner to a VPN company, then on to a website.")),
    learn("Who do you trust now?", "<p>A VPN moves your trust. The café or provider sees less, but the <strong>VPN company</strong> can now see "
          "where your traffic goes. So the company matters a great deal.</p>"
          "<p>Some free VPNs may collect data about you or show adverts. Before you choose one, read what it says it keeps, and ask an adult. "
          "At work or school, follow the rules about which VPN to use.</p>"),
    learn("The lock you already have", "<p>A web address that starts with <strong>https</strong> means that the data between your device and "
          "that website is encrypted. <strong>Encrypted</strong> means scrambled so that others cannot read it.</p><!--term-->"
          "<p>So your browser already protects a lot, with or without a VPN. But https does not tell you that a site is honest. A fake site can "
          "use it too, so check the address with care.</p>",
          terms=[term("HTTPS", "A web address that starts this way is using an encrypted link to the site.")]),
    task("Your turn: does or does not?", "<p>On the sorting board, click, or tap, a card, then tap the box where it belongs.</p>",
         BOXES_V, puts(BOXES_V), sorted_("A VPN changes who can see the traffic. It does not clean or judge anything."),
         ["Put the café owner card in A VPN usually does this.", "Put the internet provider card in A VPN usually does this.",
          "Put the anonymous card in A VPN does not do this.", "Put the malware card in A VPN does not do this.",
          "Put the fake site card in A VPN does not do this."],
         "Think of a tunnel. It hides the journey, not what waits at the end."),
    learn("Out and about", "<p>Public Wi-Fi is shared with strangers. Where you can, avoid it and use your own phone's <strong>hotspot</strong>, "
          "which shares the phone's mobile internet with your laptop. A hotspot uses your mobile data.</p><!--term-->"
          "<p>If you must use public Wi-Fi, a VPN is a sensible extra. Keep the network profile <strong>Public</strong> as well.</p>",
          terms=[term("Hotspot", "A phone sharing its internet connection with other devices.")]),
    fill("Complete the sentences.",
         ["A VPN moves your trust to the VPN [[company]].", "A VPN does not make you fully [[anonymous]].",
          "An [[https]] address means the link to the site is encrypted."],
         ["printer", "faster", "folder"],
         "A VPN hides the route from some people. It is not a cloak of invisibility."),
    quiz("Ivan switches on a VPN and then opens a fake bank page. What does the VPN do?",
         ["It cannot stop Ivan typing details into the page", "It closes the page before anything is typed", "It changes the fake page into the real one",
          "It hides the typed details from the fake site"],
         "A VPN carries your traffic. It does not judge whether a site is honest."),
    quiz("Who can usually see less when you use a VPN on café Wi-Fi?",
         ["The person who runs the café's Wi-Fi", "The company that runs the VPN", "The website that you sign in to", "The friend you send a message to"],
         "The café's owner usually sees scrambled traffic. The VPN company and the sites you use still learn things."),
    learn("What you know now", "<p>You can say what a VPN is good for and where it stops. It usually hides your traffic from the Wi-Fi owner "
          "and your provider, and you trust the VPN company instead. It does not remove malware or spot a trick for you.</p>",
          remember=["A VPN moves your trust to another company.", "It does not make you anonymous.", "It does not stop malware or fake sites."]),
)

# ---------------------------------------------------------------- 6. Something went wrong
FIX = {
    "lab": "tool", "title": "No internet at Tess's home", "icon": "wifi",
    "vars": {"step": 0, "laptop": "No internet", "other": "Not checked", "airplane": "Not checked", "boxes": "Plugged in"},
    "pages": {"main": {"title": "Try one thing at a time", "body": [
        {"facts": [["Laptop", "{laptop}"], ["Tess's phone on Wi-Fi", "{other}"], ["Airplane mode", "{airplane}"], ["Modem and router", "{boxes}"]]},
        {"button": "phone", "label": "Try another device", "icon": "screen"},
        {"button": "reset", "label": "Network reset", "icon": "undo"},
        {"button": "plane", "label": "Check Airplane mode", "icon": "wifi"},
        {"button": "modemon", "label": "Plug in modem and wait", "icon": "power"},
        {"button": "unplug", "label": "Unplug router, then modem", "icon": "power"},
        {"button": "wait", "label": "Wait 30 seconds", "icon": "clock"},
        {"button": "routeron", "label": "Plug in router and wait", "icon": "router"},
        {"button": "test", "label": "Test the internet", "primary": True, "icon": "globe"}]}},
    "buttons": {
        "phone": [{"if": {"step": 0}, "set": {"step": 1, "other": "No internet either"}, "say": "The problem is not only the laptop."},
                  {"no": "You have checked that."}],
        "plane": [{"if": {"step": 0}, "no": "First find out whether another device has the same trouble."},
                  {"if": {"step": 1}, "set": {"step": 2, "airplane": "Off"}, "say": "Airplane mode is off, so look further."},
                  {"no": "You have checked that."}],
        "unplug": [{"if": {"step": {"max": 1}}, "no": "Do the quick checks first: another device, then Airplane mode."},
                   {"if": {"step": 2}, "set": {"step": 3, "boxes": "Both unplugged"}, "say": "Both boxes are off."},
                   {"no": "They have been unplugged already."}],
        "wait": [{"if": {"step": 3}, "set": {"step": 4, "boxes": "Off for 30 seconds"}, "say": "30 seconds have passed."},
                 {"no": "Wait after the boxes are unplugged, and before plugging in."}],
        "modemon": [{"if": {"step": 3}, "no": "Wait 30 seconds first."},
                    {"if": {"step": 4}, "set": {"step": 5, "boxes": "Modem on, lights steady"}, "say": "The modem's lights have stopped blinking."},
                    {"no": "The modem cannot be plugged in at this point."}],
        "routeron": [{"if": {"step": 4}, "no": "Start the modem first, so that the router has a connection to share."},
                     {"if": {"step": 5}, "set": {"step": 6, "boxes": "Both on"}, "say": "A few minutes later, both boxes are ready."},
                     {"no": "The router cannot be plugged in at this point."}],
        "test": [{"if": {"step": 6}, "set": {"step": 7, "laptop": "Connected", "other": "Connected"}, "say": "It works."},
                 {"no": "Nothing has changed enough yet. Carry on with the next thing."}],
        "reset": [{"no": "Too soon. A network reset wipes network settings, so it is the last thing to try."}],
    },
}
BOXES_F = match([("band", "Move the router or change band"), ("forget", "Forget and rejoin"), ("plane", "Turn off Airplane mode"),
                 ("restart", "Restart modem and router")],
                [("far", "Good signal near the router, weak upstairs", "band", "Distance and walls are the likely cause."),
                 ("pass", "Only one laptop fails, after a new password", "forget", "The laptop still remembers the old details."),
                 ("air", "The taskbar shows an aeroplane", "plane", "Airplane mode switches the radio links off."),
                 ("all", "Every device has lost the internet", "restart", "A fresh connection to the provider may fix it.")])

nowifi = lesson("no-wi-fi", "Something Went Wrong? Slow or No Wi-Fi", "Find the cause of bad Wi-Fi by trying one thing at a time.",
    learn("How wide is the problem?", "<p>Start by looking around. If one device fails and the others work, the trouble is probably in that "
          "device. If every device fails, look at the modem, the router or the provider.</p>"
          "<p>Then change <strong>one thing at a time</strong> and test again. When it works, you will know what fixed it.</p>"),
    learn("Quick checks on the PC", "<p>Check that <strong>Airplane mode</strong> is off. It switches off Wi-Fi and other radio links. Then "
          "open the <strong>Get Help</strong> app and run the <strong>Network and Internet troubleshooter</strong>, a tool that looks for "
          "common faults. Do these before you unplug anything, because they are fast and disturb nobody else.</p><!--term-->",
          terms=[term("Troubleshooter", "A tool that checks for common faults and suggests or applies fixes.")]),
    learn("Restart in the right order", warn("Restarting the boxes cuts off everyone who is using them, so tell them first.")
          + steps("Unplug the router, then the modem.", "Wait 30 seconds.", "Plug in the modem. Wait for its lights to stop blinking.",
                  "Plug in the router and wait a few minutes.")
          + "<p>With one combined box, restart that box. If a modem's lights stay on when unplugged, it has a backup battery to take out.</p>",
          image=pic("restart-order.svg", "Four steps: unplug the router and modem, wait 30 seconds, start the modem, then start the router.")),
    learn("Where the router sits", "<p>A router works best in a central place, raised up and clear of walls and other things in the way. A corner "
          "or the space under a desk is a poor spot, and so is a place beside a metal cabinet. You can also try the other band. If a room "
          "still has no signal, a <strong>network extender</strong> can help.</p><!--term-->",
          terms=[term("Network extender", "A device that passes the Wi-Fi signal on so that it reaches further.")]),
    task("Your turn: what would you try first?", "<p>Match each problem with the first thing to try.</p>",
         BOXES_F, puts(BOXES_F), sorted_("Ask how many devices are affected, and where."),
         ["Put the upstairs card in Move the router or change band.", "Put the new password card in Forget and rejoin.",
          "Put the aeroplane card in Turn off Airplane mode.", "Put the every device card in Restart modem and router."],
         "One device or all of them? Near or far?"),
    learn("Forget, rejoin, and last of all reset", "<p>To make a PC join afresh, go to <strong>Settings</strong>, <strong>Network &amp; internet"
          "</strong>, <strong>Wi-Fi</strong>, <strong>Manage known networks</strong>, choose the network and press <strong>Forget</strong>. Have "
          "the password ready.</p>"
          + warn("Network reset cannot be undone with a button. Note your passwords first. VPN software may need installing again.")
          + "<p>Only if nothing else works: <strong>Advanced network settings</strong>, <strong>Network reset</strong>, <strong>Reset now</strong>. "
          "Networks may come back as Public.</p>"),
    task("Your turn: get Tess back online", "<p>Tess's laptop has no internet. Tess has a separate modem and router. Press the buttons in a "
         "sensible order. Start with <strong>Try another device</strong>, then <strong>Check Airplane mode</strong>. Then <strong>Unplug router, "
         "then modem</strong>, <strong>Wait 30 seconds</strong>, <strong>Plug in modem and wait</strong>, <strong>Plug in router and wait"
         "</strong> and <strong>Test the internet</strong>.</p>",
         FIX, [("press", {"id": i}) for i in ("phone", "plane", "unplug", "wait", "modemon", "routeron", "test")],
         [is_("laptop", "Connected", "The laptop is back online", "Carry on in order, then press Test the internet.")],
         ["Press Try another device.", "Press Check Airplane mode.", "Press Unplug router, then modem.", "Press Wait 30 seconds.",
          "Press Plug in modem and wait.", "Press Plug in router and wait.", "Press Test the internet."],
         "Look first, then restart. The modem starts before the router."),
    quiz("Your phone is online but your laptop is not, on the same Wi-Fi. Where should you look first?",
         ["At the laptop, such as Airplane mode", "At the provider, by ringing about a fault", "At the router, by buying a new one",
          "At the phone, by restarting it twice"],
         "The network works for the phone, so the laptop is the likely cause."),
    quiz("In what order do you start separate boxes again?",
         ["The modem first, and then the router", "The router first, and then the modem", "Both at once, as quickly as you can",
          "The laptop first, and then the router"],
         "The router needs the modem's connection before it can share it."),
    learn("What you know now", "<p>You can narrow down a Wi-Fi fault and try fixes in a sensible order: look at which devices fail, check the "
          "quick things, restart, move the router or change band, and forget and rejoin the network. A network reset comes last, with your passwords noted first.</p>",
          remember=["Change one thing at a time.", "Modem first, then router.", "Network reset is the last resort."]),
)

# ---------------------------------------------------------------- 7. Quiz and project
PLAN = table(["Job", "What is wanted"],
             ["Router", "Strong security, remote management off, a guest network for visitors"],
             ["Ivan's laptop at home", "Found by trusted devices; Rota folder shared with Tess only"],
             ["Mina", "1 hour on school days, web filter on"],
             ["Train station visit", "A safe way online for Ivan's laptop"],
             ["Printer upstairs will not connect", "A sensible first step"])

PROJECT = {
    "lab": "tool", "title": "Ivan's new home", "icon": "router",
    "vars": {"security": "WPA", "remote": True, "guest": False, "profile": "Public", "person": "", "school": "No limit", "web": False,
             "station": "", "first": ""},
    "pages": {
        "router": {"title": "Router", "nav": "Router", "body": [
            {"choice": "Security type", "var": "security", "options": [["WPA", "WPA"], ["WPA2 Personal", "WPA2 Personal"], ["WPA3 Personal", "WPA3 Personal"]],
             "cases": [{"if": {"to": "WPA"}, "no": "WPA is out of date."}]},
            {"switch": "Remote management", "var": "remote"},
            {"switch": "Guest network", "var": "guest", "sub": "Password already set"}]},
        "laptop": {"title": "Laptop at home", "nav": "Laptop", "body": [
            {"choice": "Network profile type", "var": "profile", "options": [["Public", "Public network"], ["Private", "Private network"]]},
            {"choice": "Rota folder: give access to", "var": "person", "options": [["Everyone", "Everyone"], ["Tess", "Tess"]], "cases": [
                {"if": {"to": "Everyone"}, "no": "Everyone means all network users. Name the person."},
                {"if": {"profile": "Public"}, "no": "The PC is hidden on a Public network. Change the profile first."}]}]},
        "family": {"title": "Family group: Mina", "nav": "Family", "body": [
            {"choice": "School days", "var": "school", "options": [["No limit", "No limit"], ["1 hour", "1 hour"], ["5 hours", "5 hours"]]},
            {"switch": "Filter websites and searches", "var": "web"}]},
        "station": {"title": "At the train station", "nav": "Station", "body": [
            {"choice": "How should Ivan go online?", "var": "station", "options": [
                ["open", "Station Wi-Fi set to Private"], ["hotspot", "Ivan's own phone hotspot"], ["vpn", "Station Wi-Fi, Public, with a VPN"]],
             "cases": [{"if": {"to": "open"}, "no": "Private lets strangers' devices find the laptop. Choose another way."}]}]},
        "printer": {"title": "Printer upstairs", "nav": "Printer", "body": [
            {"p": "The printer upstairs will not stay on the Wi-Fi. Laptops upstairs have a weak signal too."},
            {"choice": "What is the first thing to try?", "var": "first", "options": [
                ["reset", "Network reset on the laptop"], ["place", "Move the router somewhere central and high"], ["open", "Remove the Wi-Fi password"]],
             "cases": [{"if": {"to": "reset"}, "no": "A reset is the last resort, and the signal is the likely cause."},
                       {"if": {"to": "open"}, "no": "That lets anyone join and does not make the signal stronger."}]}]},
    },
}

project = lesson("computer-2-section-6-quiz-and-project", "Section 6 Quiz and Project", "Check what you know, then set up a safe home network.",
    learn("Before you start", "<p>Six questions come first. Then you will set up Ivan's new home: the router, the laptop, Mina's limits, a day "
          "out and a weak signal. Everything in it comes from this section. If you are unsure of an answer, read the explanation and go back to "
          "that lesson.</p>"),
    quiz("Which password should you never hand to a visitor?",
         ["The admin password for the router's settings", "The password for the guest network", "The password on a ticket for café Wi-Fi",
          "A password that you made up for the visitor"],
         "The admin password controls the whole router. Visitors need only the guest network."),
    quiz("What does a router do in a home?",
         ["It shares one internet connection with devices", "It stores the family's photos and documents", "It removes malware from every laptop",
          "It prints pages sent from any phone"],
         "The router passes the connection between your devices and the modem."),
    quiz("What does the Public network profile do?",
         ["It hides your PC from others on the network", "It lets everyone on the network open your files", "It makes the Wi-Fi reach further indoors",
          "It hides your traffic from the internet provider"],
         "Public keeps the PC hidden. It is not a VPN."),
    quiz("Which of these can a VPN usually do?",
         ["Hide your traffic from the owner of the Wi-Fi", "Make sure that a shopping site is honest", "Clean up malware that is already there",
          "Keep you unknown to everyone on the internet"],
         "A VPN scrambles the journey to the VPN company. It does not check sites or clean PCs."),
    quiz("A child is often asking why the laptop stops at bedtime. What helps most?",
         ["Explain the rule and look at it together", "Make the limit stricter without a word", "Tell the child that questions are not allowed",
          "Remove the child's account from the PC"],
         "Limits work best with talking. The child should know what is set and why."),
    quiz("Only one PC cannot join the Wi-Fi after its password was changed. What is a good first step?",
         ["Forget the network on that PC, then join again", "Reset every setting on the router", "Buy a network extender for the hall",
          "Turn the router's firewall off"],
         "The PC may be using the old details. Forgetting the network makes it ask again."),
    task("Project: set up Ivan's new home", PLAN
         + "<p>Work through the pages <strong>Router</strong>, <strong>Laptop</strong>, <strong>Family</strong>, <strong>Station</strong> and "
         "<strong>Printer</strong>. Change each setting to match the table. On a real router, you would write down the old settings first.</p>",
         PROJECT,
         [("choose", {"var": "security", "to": "WPA3 Personal"}), ("turn", {"var": "remote", "on": False}), ("turn", {"var": "guest", "on": True}),
          ("go", {"page": "laptop"}), ("choose", {"var": "profile", "to": "Private"}), ("choose", {"var": "person", "to": "Tess"}),
          ("go", {"page": "family"}), ("choose", {"var": "school", "to": "1 hour"}), ("turn", {"var": "web", "on": True}),
          ("go", {"page": "station"}), ("choose", {"var": "station", "to": "hotspot"}), ("go", {"page": "printer"}),
          ("choose", {"var": "first", "to": "place"})],
         [is_("security", "WPA3 Personal", "The router uses WPA3 Personal", "This router offers WPA3. Choose it on the Router page."),
          is_("remote", False, "Remote management is off", "On Router, switch Remote management off."),
          is_("guest", True, "Visitors have a guest network", "On Router, switch Guest network on."),
          is_("profile", "Private", "The laptop can be found at home", "On Laptop, choose Private network."),
          is_("person", "Tess", "The Rota folder is shared with Tess only", "On Laptop, choose who gets the folder."),
          is_("school", "1 hour", "Mina's school day time is set", "On Family, set School days."),
          is_("web", True, "The web filter is on", "On Family, switch the filter on."),
          check("did", "Ivan has a safe way online at the station", "On Station, choose a safe way to get online.", act="choose",
                args={"var": "station"}),
          is_("first", "place", "The weak signal is tackled sensibly", "On Printer, think about where the router sits.")],
         ["Choose WPA3 Personal.", "Switch off Remote management.", "Switch on Guest network.", "Choose Laptop, then Private network.",
          "Choose Tess for the Rota folder.", "Choose Family, then 1 hour.", "Switch on the web filter.",
          "Choose Station, then the phone hotspot or the VPN.", "Choose Printer, then move the router."],
         "The table gives all five jobs. Open each page in turn.", project=True),
    learn("What you know now", "<p>You can explain how a home network fits together, lock down a router, share with care, set fair limits for a "
          "child, say what a VPN can and cannot do and fix common Wi-Fi faults. Those are useful skills for any home.</p>",
          remember=["Strong passwords and WPA3 or WPA2 protect the Wi-Fi.", "Share the least you need with people you trust.",
                    "Talk about limits, and fix faults one step at a time."]),
)

L = [how, wifi_safe, share, child, vpn, nowifi, project]

if __name__ == "__main__":
    write(6, L)
