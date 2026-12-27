"""Computer Basics (Beginner), Section 9: Everyday Life Online. See computer_course_lib.py."""
from computer_course_lib import *

# The pictures of this section: file name in images/computer-course/ -> drawing brief. Own drawings only, 640x480, text 20px or more,
# no real logos, no arrows through boxes, no text on lines. "section-9" is the brief for the 480x340 section picture.
PICTURES = {
    "needed-or-optional.svg": "A simple paper-style web form with three boxes and two tick boxes. The first box is labelled 'Name' with a star and the "
        "word 'Required', the second 'Email' with a star and 'Required', the third 'Phone' with 'Optional'. Below, a ticked box 'Send me offers' with a "
        "note beside it 'Already ticked', and an empty box 'I agree'.",
    "total-with-delivery.svg": "A shop basket shown as a short receipt: a packet of seeds and a pair of garden gloves as two lines, then a line with a "
        "small van 'Delivery', then a thick rule and a larger line 'Total' circled. No prices or money symbols.",
    "ways-to-pay.svg": "Three cards side by side, each with a simple symbol and a short label: a plain payment card with a green tick 'Card', a "
        "shield beside a phone with a green tick 'Payment service', and a bank building with a red warning triangle 'Bank transfer'.",
    "your-own-way-in.svg": "Three paths lead to a small bank building. Two paths are solid green: one starts at a phone app 'Official app', one at "
        "an address bar 'Type the address'. The third path is broken and red and starts at a text message with a link 'Link in a message'.",
    "video-call-buttons.svg": "A laptop screen showing a video call with one friendly drawn gardener, and four large round buttons below, each with "
        "a label under it: a microphone 'Mute', a camera 'Camera', a soft cloudy square 'Blur', a red telephone 'Leave'.",
    "credit-under-a-picture.svg": "A framed drawing of a field of sunflowers with a caption strip under it reading 'Photo: Ana Reyes', and a second "
        "small line 'Free to use'. A small label beside the caption: 'Credit'.",
    "think-before-you-post.svg": "A phone with a message not yet sent, and beside it three small signs in a column: a question mark 'Is it kind?', "
        "a tick 'Is it true?', two people 'Do they mind?'.",
    "section-9": "Section picture, 480x340: a garden office desk with a laptop showing a friendly video call, a parcel of seed packets, a payment "
        "card lying face down and a pair of garden gloves. A sunflower in a jar. No words needed.",
}


def browser(page):
    return {"open": [["browser", {"page": page}]]}


def go(address):
    return ("open", {"app": "browser", "page": address})


def link(to):
    return ("web_link", {"to": to})


def add_to_basket(item, qty):
    return ("shop_add", {"item": item, "qty": qty})


def order(delivery, save=False):
    return ("shop_checkout", {"delivery": delivery, "pay": "card", "save_card": save})


def library(**values):
    v = {"name": "Tess Moore", "email": "tess@greenlane.example", "birth_year": "", "phone": "", "offers": False, "agree": True}
    v.update(values)
    return ("web_form", {"form": "library", "values": v})


def puts(cards):
    return [("put", {"card": c["id"], "box": c["box"]}) for c in cards]


def card(id, label, box, why):
    return {"id": id, "label": label, "box": box, "why": why}


def line(id, text, clue, why, look=None):
    return {"id": id, "text": text, "clue": clue, "why": why, **({"look": look} if look else {})}


def taps(*ids):
    return [("tap", {"id": i}) for i in ids]


FORM_CARDS = [
    card("name", "Name, marked Required", "must", "The form says it is required."),
    card("email", "Email, with a star that means needed", "must", "This form says a star means you must fill it in."),
    card("phone", "Phone number, marked Optional", "may", "Optional means you can leave it empty."),
    card("birthday", "Birthday, marked Optional", "may", "A seed club does not need it, and it is optional."),
    card("offers", "Send me offers, already ticked", "read", "It was ticked for you. Untick it if you do not want offers."),
    card("share", "Share my details, already ticked", "read", "Your details could go to other companies. Untick it if you do not agree."),
]

HELP_CARDS = [
    card("broken", "A watering can arrives broken", "shop", "Tell the shop first. It can replace it or return your money."),
    card("twice", "One order shows as paid twice", "shop", "Check if one is still pending, then ask the shop. If that fails, call the bank."),
    card("unknown", "A payment you did not make", "bank", "Someone may have your card. Tell the bank at once."),
    card("typed", "You typed card details on a scam page", "bank", "The bank can block the card before more money goes."),
    card("paid", "You paid money to a scammer", "bank", "Ask the bank or payment company to stop or reverse it."),
    card("text", "A scam text came, you did nothing", "report", "No money moved. Report it, then delete it."),
]

CALL_CARDS = [
    card("mute", "Mute when you are not speaking", "good", "It stops kettles, dogs and coughs from filling the call."),
    card("ask", "Ask before you record a call", "good", "People have a right to know they are being recorded."),
    card("test", "Test your sound before the call", "good", "Nobody has to wait while you find the buttons."),
    card("shout", "Write a whole message in CAPITALS", "no", "Capitals can read as shouting."),
    card("share", "Post the meeting link for anyone", "no", "Strangers could join. Send the link only to the people invited."),
    card("photo", "Share a picture of a caller, unasked", "no", "Ask first. It is their face."),
]

POST_CARDS = [
    card("own", "Post your own photo of your beans", "ok", "It is your photo, and nobody else is in it."),
    card("thanks", "Thank Ivan in the group for his help", "ok", "A kind, true message is a good one to send."),
    card("angry", "Send a rude reply while you are angry", "stop", "Wait first. Copies can stay even if you delete it."),
    card("face", "Post a child's photo without asking", "stop", "Ask a parent or carer first."),
    card("copy", "Post a stranger's picture as your own", "stop", "Someone else made it, so it is not yours to claim."),
    card("rumour", "Pass on news you have not checked", "stop", "If it is wrong, you have helped to spread it."),
]

L = [
    lesson("accounts-and-forms", "Accounts and Forms", "Fill in online forms, give only what is needed and check the ticks.",
        learn("Why sites ask for an account", "<p>Tess wants to borrow gardening books, so the library asks her to join. Many websites ask you to make an "
              "<strong>account</strong>: your own space there, with your name and a password.</p>"
              "<p>You do not always need one. Some shops offer <strong>guest checkout</strong>, which means you buy without an account. "
              "That is one less password to look after.</p>"
              "<p>If you do make an account, give it a strong password that you use nowhere else.</p>"),
        learn("Needed or optional?", "<p>A form is a set of boxes to fill in. A <strong>required</strong> box must be filled in. It is often marked with "
              "a star or the word <strong>required</strong>. Read the form to see what its marks mean.</p><!--term-->"
              "<p>An <strong>optional</strong> box can stay empty. Give only what is really needed. A shop needs an address to post to you, "
              "but it may not need your birthday.</p>",
              terms=[term("Required", "Must be filled in before a form can be sent.")],
              image=pic("needed-or-optional.svg", "A web form with two required boxes, one optional box and a box that is already ticked.")),
        learn("Boxes ticked for you", "<p>Some forms arrive with a box already ticked. It is called a <strong>pre-ticked</strong> box. It may agree to "
              "offers by email, to sharing your details, or even to an extra charge.</p><!--term-->"
              "<p>Read the words beside every tick box before you send a form. Take the tick away from anything that you do not agree to.</p>"
              "<p>If a form is refused, a message usually says which box needs attention.</p>",
              terms=[term("Pre-ticked box", "A box that already has a tick in it when the page opens.")]),
        learn("Try it: look at the library form", "<p>This practice browser shows a form to join City Library. Type only the made-up details, never your own.</p>"
              + steps("Click, or tap, each box and read its label.", "Press <strong>Send the form</strong> while it is empty. Read the message.",
                      "Notice which tick box is already ticked."),
              win=browser("citylibrary.example/join")),
        task("Your turn: join with less", warn("Use only Tess's made-up details here. Never type your own into this practice form.")
             + "<p>Click, or tap, the form and join the library for Tess. Her name is <strong>Tess Moore</strong> and her email is "
             "<strong>tess@greenlane.example</strong>. Give only what is needed, say no to offers, agree to the library rules and send it.</p>",
             browser("citylibrary.example/join"), [library()],
             [check("is", "Tess's name and email were sent", "Fill in both boxes marked needed, then send the form.", what="web.forms.library.email", is_="tess@greenlane.example"),
              check("is", "No phone number was given", "Phone is optional, so leave it empty and send again.", what="web.forms.library.phone", is_=""),
              check("is", "No year of birth was given", "Year of birth is optional, so leave it empty and send again.", what="web.forms.library.birth_year", is_=""),
              check("is", "Tess said no to offers", "Take the tick away from the offers box, then send again.", what="web.forms.library.offers", is_=False)],
             ["Type Tess Moore as the full name.", "Type tess@greenlane.example as the email.", "Leave phone and year of birth empty.",
              "Untick the offers box.", "Tick the library rules box.", "Press Send the form."],
             "Read the word in brackets beside each box."),
        task("Your turn: change an answer", "<p>Ivan filled in the form for Tess, but left offers switched on and added a phone number that the library "
             "does not need. Click, or tap, <strong>Change my answers</strong>, put both right and send the form again.</p>",
             {**browser("citylibrary.example/join"),
              "state": {"web": {"forms": {"library": {"name": "Tess Moore", "email": "tess@greenlane.example", "birth_year": "", "phone": "01632 960777",
                                                      "offers": True, "agree": True}}}}},
             [library()],
             [check("is", "Offers are now switched off", "Open the answers again, untick offers and send.", what="web.forms.library.offers", is_=False),
              check("is", "The phone number is removed", "Empty the phone box completely, then send.", what="web.forms.library.phone", is_="")],
             ["Choose Change my answers.", "Delete the phone number.", "Untick the offers box.", "Press Send the form."],
             "The button for changing is under the answers that were sent."),
        learn("Sign out on a shared PC", "<p>To <strong>sign out</strong> is to leave your account, so the next person cannot use it.</p><!--term-->"
              "<p>On a PC at a library, school or club, look for <strong>Sign out</strong> or <strong>Log out</strong>, often under your name or picture. "
              "Do this before you leave. Closing the tab may leave you signed in.</p>"
              "<p>Do not let a shared PC save your password. If it asks, say no.</p>",
              terms=[term("Sign out", "Leave your account on a website or PC, so others cannot use it.")]),
        task("Your turn: sort a seed club form", "<p>A seed club has its own form. Click, or tap, a card, then choose the box where it belongs.</p>",
             {"lab": "match",
              "boxes": [{"id": "must", "label": "Must fill in"}, {"id": "may", "label": "Can leave empty"}, {"id": "read", "label": "Check the tick"}],
              "cards": FORM_CARDS},
             puts(FORM_CARDS),
             [check("is", "Every part of the form is sorted", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
             ["Put name and email in Must fill in.", "Put phone and birthday in Can leave empty.", "Put the two ticked boxes in Check the tick."],
             "Look for the words required, optional and ticked."),
        quiz("You find a box that is already ticked at the end of a form. What should you do?",
             ["Read it, then untick it if you disagree", "Leave it alone, as the site chose it for you", "Untick each box, without reading any words", "Close the form and give up on joining it"],
             "A ticked box can agree to offers, sharing or charges. Reading it lets you choose for yourself. Some boxes, such as agreeing to rules, are needed."),
        learn("What you know now", "<p>You can fill in a form and keep control of what you give away.</p>",
              remember=["Fill what is needed, and leave optional boxes empty if you wish.", "Read every tick box before you send.",
                        "Sign out on a shared PC."]),
    ),
    lesson("shop-and-pay-safely", "Shop and Pay Safely", "Check a shop, watch the total and choose a safer way to pay.",
        learn("Who is selling?", "<p>Before you buy from a shop that is new to you, check it. Read reviews on a consumer site that you trust. "
              "Look for a way to contact the shop and rules for sending things back.</p>"
              "<p>Type the shop's address, or search for it. Read the results before you choose, as the first may be an advert. "
              "Do not go in through a link that somebody sent you.</p>"
              "<p>A padlock shows that the connection is private. It does not show that the shop is honest.</p>"),
        task("Your turn: check the shop first", "<p>Tess wants seeds from Seed Shop. Click, or tap, its pages to find how to contact it and how to "
             "return things.</p>",
             browser("seedshop.example"), [link("seedshop.example/contact"), link("seedshop.example/returns")],
             [check("is", "You found the contact details", "Open the Contact page of the shop.", what="web.seen", has="seedshop.example/contact"),
              check("is", "You read the returns rules", "Open the Returns page of the shop.", what="web.seen", has="seedshop.example/returns")],
             ["Open the Contact page.", "Open the Returns page."],
             "The shop's own pages are listed near the top."),
        learn("Basket and total", "<p>Online shops have a <strong>basket</strong>, a list of the things that you plan to buy. The "
              "<strong>checkout</strong> is the page where you finish and pay.</p><!--term--><!--term-->"
              "<p>Delivery can add to the price, so read the <strong>total</strong> before you pay. Check how many of each item there are, "
              "and where the parcel will go.</p>"
              "<p>After paying, keep the order email or receipt. It helps if something goes wrong.</p>",
              terms=[term("Basket", "The list of things you have chosen in an online shop."), term("Checkout", "The page where you choose delivery and pay.")],
              image=pic("total-with-delivery.svg", "A short receipt with two items, a delivery line and the total circled.")),
        learn("Ways to pay", "<p>A <strong>credit card</strong> usually gives the most protection. A <strong>debit card</strong> gives less, though a bank "
              "may still get money back for you. Rules differ between countries. A trusted payment service can keep your card details away from "
              "the shop, so read its terms.</p>"
              + warn("Do not pay a shop you do not know by bank transfer. The money is very hard to get back. A seller who insists on a transfer, gift cards or "
                     "cryptocurrency (internet money) is showing a sign of a scam."),
              image=pic("ways-to-pay.svg", "A card and a payment service with ticks, and a bank transfer with a warning sign.")),
        task("Your turn: buy for the garden", "<p>Click or tap to buy <strong>1 pair of garden gloves</strong> and <strong>2 packets of bean "
             "seeds</strong>. Tess will collect them. Pay with her practice card and do not save it in the shop. You never type a card number.</p>",
             browser("seedshop.example"),
             [add_to_basket("gloves", 1), add_to_basket("bean-seeds", 2), link("seedshop.example/checkout"), order("collect")],
             [check("is", "The right things were ordered", "You need 1 pair of gloves and 2 bean seeds, collected, so the total is £11.00.", what="web.orders[delivery=collect].total", is_=11),
              check("is", "The card was not saved", "Leave the box for saving the card empty.", what="web.orders[delivery=collect].save_card", is_=False)],
             ["Add 1 pair of garden gloves.", "Choose 2 and add the bean seeds.", "Go to checkout.", "Choose to collect from the shop.",
              "Choose Tess's practice card.", "Leave the save box empty.", "Press Place the order."],
             "Check the number beside each item before you add it."),
        learn("Free trials and subscriptions", "<p>A <strong>subscription</strong> takes money again and again, for example each month, until you "
              "cancel it. A <strong>free trial</strong> often turns into one.</p><!--term--><!--term-->"
              "<p>Before you start a trial, find how long it lasts, what it costs afterwards and how to cancel. Put the cancel date in a calendar. "
              "Keep proof that you cancelled, and check your bank statement.</p>"
              "<p>Removing an app may not stop the payments.</p>",
              terms=[term("Subscription", "A payment that repeats until you cancel it."), term("Free trial", "Time to try something before you have to pay.")]),
        task("Your turn: a sale that rushes you", "<p>Ivan found a page with a huge seed sale. Click, or tap, each warning sign, then decide.</p>",
             {"lab": "spot", "kind": "page", "from": "Mega Seed Sale", "address": "seed-sale-90.example",
              "from_why": "A site can call itself anything, so judge the other signs.",
              "address_clue": {"id": "addr", "why": "The address is built around a huge discount, not a shop's name."},
              "lines": [line("off", "90% OFF everything!", True, "A price far too good to be true is a warning.", "heading"),
                        line("clock", "Hurry! Offer ends in 4 minutes.", True, "A countdown is there to stop you thinking."),
                        line("seeds", "Tomato seeds and watering cans.", False, "Selling seeds and tools is normal for a garden shop."),
                        line("words", "Quality garanteed for all costumers.", True, "Spelling mistakes can be a sign of a careless or false shop."),
                        line("pay", "We take bank transfer only.", True, "Money sent by transfer is very hard to get back."),
                        line("basket", "Add to basket", False, "A basket button is normal.", "button")],
              "verdict": "scam", "after": "Close the page. Buy from a shop that you have checked."},
             taps("addr", "off", "clock", "words", "pay") + [("verdict", {"is": "scam"})],
             [check("is", "You found the signs and judged the page", "Find every warning sign, then choose whether it is a scam.", what="done", is_=True)],
             ["Choose the address.", "Choose the huge discount.", "Choose the countdown.", "Choose the spelling mistakes.", "Choose the bank transfer line.", "Decide that it is a scam."],
             "Look at the price, the rush, the spelling and the way to pay."),
        fill("Choose the right word for each gap.",
             ["Look at the [[total]] with delivery before you pay.", "Do not pay an unknown shop by bank [[transfer]].",
              "Before a free trial, find out how to [[cancel]]."],
             ["password", "picture"], "The total shows the real price, a bank transfer is hard to undo and a trial can turn into payments."),
        quiz("A seller you do not know says you must pay by bank transfer. What is the wisest choice?",
             ["Do not pay, and look for another shop", "Pay half now and the rest on arrival", "Pay, but save a copy of their message", "Ask them for a bigger discount first"],
             "Insisting on a transfer is a sign of a scam, and the money is very hard to get back."),
        learn("What you know now", "<p>You can shop online with your eyes open.</p>",
              remember=["Check a new shop before you buy.", "Read the total, then pay in a protected way.", "Know how to cancel before a free trial starts."]),
    ),
    lesson("online-banking-and-services", "Something Went Wrong? Money and Accounts", "Reach your bank safely and fix money problems calmly.",
        learn("Go in your own way", "<p><strong>Online banking</strong> means looking after your money on a website or app. Use your bank's official app, "
              "or type its address yourself. A saved favourite that you made is fine too.</p><!--term-->"
              "<p>Never go to a bank through a link in a message. Sign out when you have finished. Never tell a caller or a message your "
              "password, PIN or one-time code. A <strong>one-time code</strong> is a number sent to you to use once.</p>",
              terms=[term("Online banking", "Seeing and moving your money on your bank's website or app.")],
              image=pic("your-own-way-in.svg", "Reach a bank by its app or a typed address, not by a link in a message.")),
        task("Problem 1: a parcel fee text", "<p>Tess gets this text and worries about her seed order. Click, or tap, the warning signs, then decide.</p>",
             {"lab": "spot", "kind": "text", "from": "Parcel Team", "address": "07700 900456",
              "from_why": "Anybody can type any name, so a name alone tells you little.",
              "address_why": "A number alone does not show whether a text is honest.",
              "lines": [line("hello", "Hello, your parcel is at our depot.", False, "Parcels do wait at depots. This line alone is not a warning."),
                        line("fee", "Pay a small fee to get it sent.", True, "A surprise fee is a common trick to get card details."),
                        line("rush", "Act today or it goes back.", True, "Rushing you is meant to stop you checking."),
                        line("url", "parcel-fee.example.net/pay", True, "A link in a surprise text can lead to a false page or harmful software.", "link")],
              "verdict": "scam",
              "after": "Do not tap the link. Check on the delivery company's own website. In the UK you can forward the text to 7726. Elsewhere, tell your phone company or fraud service."},
             taps("fee", "rush", "url") + [("verdict", {"is": "scam"})],
             [check("is", "You spotted the signs and judged the text", "Find every warning sign, then choose whether it is a scam.", what="done", is_=True)],
             ["Choose the fee line.", "Choose the line that rushes you.", "Choose the link.", "Decide that it is a scam."],
             "Think about money, hurry and links."),
        task("Problem 2: the wrong order", "<p>Tess's basket holds <strong>3 watering cans</strong>, but she wants <strong>1</strong>. Click, or tap, "
             "to remove them. Then add 1, collect it and pay with her practice card without saving it.</p>",
             {**browser("seedshop.example/checkout"), "state": {"web": {"basket": {"watering-can": 3}}}},
             [("shop_remove", {"item": "watering-can"}), link("seedshop.example"), add_to_basket("watering-can", 1), link("seedshop.example/checkout"), order("collect")],
             [check("is", "Only one watering can was ordered", "Remove the three, add one, and order it to collect. The total is £12.00.", what="web.orders[delivery=collect].total", is_=12),
              check("is", "The card was not saved", "Leave the box for saving the card empty.", what="web.orders[delivery=collect].save_card", is_=False)],
             ["Remove the watering cans.", "Open the Shop page.", "Add 1 watering can.", "Go to checkout.", "Choose to collect.",
              "Choose Tess's practice card.", "Press Place the order."],
             "Change the basket before you place the order."),
        learn("Already ordered, or charged twice?", "<p>If you ordered the wrong thing, contact the shop at once and keep your order number.</p>"
              "<p>If a payment shows twice, check whether one says <strong>pending</strong>. That means the money is held but the payment is not "
              "finished. It often drops off. If both are taken, ask the shop, then your bank.</p><!--term-->"
              "<p>A missing or wrong item? Tell the shop first. Then ask your card company or payment service about getting money back.</p>",
              terms=[term("Pending", "Waiting: the payment is not finished yet.")]),
        task("Problem 3: who do you call?", "<p>Money problems need different helpers. Click, or tap, each card and choose who to go to first.</p>",
             {"lab": "match",
              "boxes": [{"id": "shop", "label": "The shop"}, {"id": "bank", "label": "Your bank"}, {"id": "report", "label": "Report the scam"}],
              "cards": HELP_CARDS},
             puts(HELP_CARDS),
             [check("is", "Every problem has its first step", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
             ["Send the broken can and the double charge to the shop.", "Send the three money losses to the bank.", "Send the unanswered scam text to Report the scam."],
             "If money or card details have gone to a stranger, go to the bank."),
        task("Problem 4: \"Your account is locked\"", "<p>A message says Tess is locked out of her bank. Click, or tap, the warning signs, then decide.</p>",
             {"lab": "spot", "kind": "email", "from": "Leafy Bank", "address": "help@leafy-bank-alerts.example.net", "subject": "Your account is locked",
              "from_why": "A scammer can copy a bank's name.",
              "address_clue": {"id": "addr", "why": "Extra words in the address can mean it is not from the bank."},
              "lines": [line("dear", "Dear customer,", False, "Real and false emails can both start like this."),
                        line("lock", "There were wrong tries on your account.", False, "This can happen for real, which is why scammers copy it."),
                        line("hour", "Act in 1 hour or lose your money.", True, "A threat with a short time limit is a warning."),
                        line("code", "Reply with your one-time code.", True, "A code is for you alone. Never send it to anyone."),
                        line("button", "Unlock my account", True, "A link in a message may lead to a false sign-in page.", "button")],
              "verdict": "scam",
              "after": "If you are really locked out, open the official app and choose Forgot password, or ring the number on your card."},
             taps("addr", "hour", "code", "button") + [("verdict", {"is": "scam"})],
             [check("is", "You spotted the signs and judged the email", "Find every warning sign, then choose whether it is a scam.", what="done", is_=True)],
             ["Choose the address.", "Choose the time limit.", "Choose the request for a code.", "Choose the button.", "Decide that it is a scam."],
             "Look at who sent it, the rush, what it asks for and where the button goes."),
        learn("If money has already gone", "<p>Stay calm. Scammers trick clever and careful people, so it is not your fault.</p>"
              "<p>Contact your bank or payment company straight away, using its app or the number on your card. Say it was fraud and ask them "
              "to stop or reverse the payment. Then report it to the police or fraud service in your country.</p>"
              "<p>You may not get all the money back, but acting quickly helps. Keep the messages as proof.</p>"),
        quiz("You are locked out of your bank account. What is the safest way to get back in?",
             ["Use the official app or ring the bank", "Press the link in a message about it", "Ask a stranger online to unlock it", "Keep guessing the password until right"],
             "Your bank's own app, website or phone number leads to real help. Links and strangers may not."),
        learn("What you know now", "<p>You know how to reach your bank and what to do when money goes wrong.</p>",
              remember=["Reach your bank by its app or an address you typed.", "Never share a password, PIN or one-time code.",
                        "If money has gone, tell the bank straight away."]),
    ),
    lesson("video-calls-and-messages", "Video Calls and Messages", "Join a call, use the buttons and be good company.",
        learn("Before you join", "<p>A <strong>video call</strong> lets you see and hear people over the internet. You need a microphone to be heard, "
              "a camera to be seen, and speakers or headphones to hear.</p>"
              "<p>Look at what your camera can see. Move private letters out of view. You can <strong>blur</strong> the background, which makes "
              "the room behind you fuzzy. It helps privacy, but it may not hide everything.</p><!--term-->",
              terms=[term("Background blur", "A setting that makes the room behind you look fuzzy in a video call.")]),
        learn("The buttons in a call", "<p>Most call apps have buttons much like these.</p>"
              + bullets("<strong>Microphone</strong>: turn it off to <strong>mute</strong>, so others cannot hear you.",
                        "<strong>Camera</strong>: turn your picture on or off. Muting does not do this.",
                        "<strong>Chat</strong>: type a message to people in the call.",
                        "<strong>Raise hand</strong>: ask to speak.", "<strong>Leave</strong>: end the call for you.")
              + "<!--term--><p>Watch for a sign that the call is being recorded.</p>",
              terms=[term("Mute", "Switch off your microphone so others cannot hear you.")],
              image=pic("video-call-buttons.svg", "A video call on a laptop with buttons for mute, camera, blur and leave.")),
        learn("Try it: your first practice call", "<p>This call is only pretend. Your own camera and microphone are never used.</p>"
              + steps("Click, or tap, <strong>Camera</strong> to see the practice picture.", "Try <strong>Blur</strong> on and off.",
                      "Choose <strong>Join the call</strong>, then try <strong>Say hello</strong> with the microphone off."),
              win={"lab": "call"}),
        task("Your turn: ready for Ivan", "<p>Ivan is waiting. Click or tap to turn on the camera, blur the background and turn on the microphone. "
             "Join the call and say hello.</p>",
             {"lab": "call"}, [("camera", {"on": True}), ("background", {"to": "blur"}), ("mic", {"on": True}), ("join", {}), ("speak", {})],
             [check("is", "Your camera is on", "Turn the camera on.", what="camera", is_=True),
              check("is", "The room behind you is blurred", "Switch the blur on.", what="background", is_="blur"),
              check("is", "Ivan has heard you", "Turn the microphone on, join, then say hello.", what="heard", is_=True)],
             ["Turn on the camera.", "Turn on blur.", "Turn on the microphone.", "Join the call.", "Say hello."],
             "Set up first, then join."),
        task("Fault: \"You are muted\"", "<p>Tess is talking, but Ivan says he cannot hear a thing. Click, or tap, the button that fixes it, then "
             "say hello. Send the chat message <strong>Sorry, I was muted</strong> too.</p>",
             {"lab": "call", "joined": True, "camera": True}, [("mic", {"on": True}), ("speak", {}), ("chat", {"text": "Sorry, I was muted"})],
             [check("is", "Ivan can hear you now", "Turn the microphone on, then say hello.", what="heard", is_=True),
              check("did", "You sent a chat message", "Type the message in the chat box and send it.", act="chat")],
             ["Turn on the microphone.", "Say hello.", "Type Sorry, I was muted.", "Press Send."],
             "Look at the label under your small picture."),
        learn("Sharing your screen", warn("Sharing the whole screen can show others your email, messages and files. Close private things first.")
              + "<p>To <strong>share</strong> is to let others see something on your screen. Where you can, share one <strong>window</strong>, "
              "the box that one app is in, and not the whole screen.</p>"
              "<p>Stop sharing as soon as you have shown what you meant to show.</p>"),
        task("Your turn: show the plant list", "<p>Ivan wants to see Tess's plant list. Click or tap to share <strong>one window</strong>. "
             "Then stop sharing and leave the call.</p>",
             {"lab": "call", "joined": True, "mic": True, "camera": True}, [("share", {"what": "window"}), ("stop_share", {}), ("leave", {})],
             [check("is", "Ivan saw one window", "Choose to share one window, not the whole screen.", what="shared", is_=True),
              check("did", "You stopped sharing", "Press the button that stops sharing.", act="stop_share"),
              check("is", "You left the call", "Press Leave when you have finished.", what="left", is_=True)],
             ["Share one window.", "Stop sharing.", "Leave the call."], "One window shows the list and nothing else."),
        task("Your turn: good company", "<p>Manners matter in calls and in typed messages. Click, or tap, each card and choose a box.</p>",
             {"lab": "match", "boxes": [{"id": "good", "label": "Good manners"}, {"id": "no", "label": "Not a good idea"}], "cards": CALL_CARDS},
             puts(CALL_CARDS),
             [check("is", "All the cards are sorted", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
             ["Put muting, asking and testing in Good manners.", "Put the other three in Not a good idea."],
             "Think about how the other people would feel."),
        quiz("Others on a call cannot hear you speak. What should you check first?",
             ["Whether your microphone is muted", "Whether your camera is turned on", "Whether your background is blurred", "Whether your hand is still raised"],
             "A muted microphone is a very common reason. The camera and the blur only change the picture."),
        learn("What you know now", "<p>You can join a call, fix silence and leave politely.</p>",
              remember=["Check the camera view before you join.", "Mute when you are not speaking.", "Share one window, then stop sharing."]),
    ),
    lesson("kind-and-careful-online", "Kind, Careful and Fair", "Be kind, block trouble, rest your eyes and use pictures fairly.",
        learn("Think before you post", "<p>To <strong>post</strong> is to put words or pictures online for others to see. Stop for a moment first. "
              "Is it kind? Is it true? Would the people in it mind?</p>"
              "<p>You can delete a post, but copies may stay. Someone may have saved or shared it already.</p>"
              "<p>Typed words have no tone of voice, so a joke can sound rude. If you feel angry, wait and reply later.</p>",
              image=pic("think-before-you-post.svg", "A message waiting to be sent, with three questions: is it kind, is it true, do they mind.")),
        learn("Block, report and tell", "<p>If somebody is unkind or frightening online, you do not have to answer. To <strong>block</strong> a person "
              "stops them contacting you there. To <strong>report</strong> them tells the people who run the site or app.</p><!--term-->"
              "<p>Keep a copy of the messages, then tell someone you trust. A child should tell a trusted adult. If you are in danger, "
              "contact the police.</p><p>It is not your fault that someone chose to be unkind.</p>",
              terms=[term("Block", "Stop a person from sending you messages in an app or site.")]),
        task("Your turn: post it or not?", "<p>Tess runs a garden group chat. Click, or tap, each card and choose a box.</p>",
             {"lab": "match", "boxes": [{"id": "ok", "label": "Fine to post"}, {"id": "stop", "label": "Stop and think"}], "cards": POST_CARDS},
             puts(POST_CARDS),
             [check("is", "All the cards are sorted", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
             ["Put your bean photo and the thank you in Fine to post.", "Put the other four in Stop and think."],
             "Ask whether it is kind, true and yours to share."),
        learn("Take screen breaks", "<p>Screens can hold your attention for longer than you planned. Get up, stretch and look at something far away "
              "from time to time.</p>"
              "<p>You might set a timer, or keep meals and bedtime free of screens. Notice how you feel. If a site or game often leaves you "
              "upset or tired, spend less time on it, and talk to someone about it.</p>"),
        learn("Pictures belong to someone", "<p><strong>Copyright</strong> gives the maker of a picture, song or piece of writing control over who copies "
              "it. In most countries it is automatic, with no symbol needed.</p><!--term-->"
              "<p>A <strong>licence</strong> says what you may do with a work. Some allow free use if you give <strong>credit</strong>, which means "
              "naming the maker. Credit alone does not give you permission, and free to look at does not mean free to use.</p><!--term--><!--term-->",
              terms=[term("Copyright", "A maker's right to control who may copy their work."), term("Licence", "The rules that say how you may use a work."),
                     term("Credit", "Naming the person who made something.")],
              image=pic("credit-under-a-picture.svg", "A sunflower picture with a credit line under it naming its maker.")),
        learn("Read the licence", "<p>Good credit gives the <strong>title</strong>, the <strong>maker</strong>, where you found it and the licence.</p>"
              "<p><strong>Creative Commons</strong> is a well-known family of licences. Each of its licences asks for credit. "
              "Some also say no selling, or no changes, so read which one it is.</p>"
              "<p><strong>All rights reserved</strong> means ask the owner before you use it.</p>"),
        task("Your turn: a picture for the poster", "<p>Tess needs a sunflower picture for the open day. Click, or tap, the picture on Open Pics that "
             "she may use and download it. Read each licence first.</p>",
             browser("openpics.example"), [("web_download", {"file": "sunflower-field"})],
             [check("is", "The sunflower picture is in Downloads", "Read the licences, then download the sunflower field.", what="web.downloads", has="sunflower-field")],
             ["Read the licence under each picture.", "Download the sunflower field."], "One picture says Free to use."),
        task("Your turn: keep the credit", "<p>Tess downloads the tomato basket picture and must remember who made it. Click, or tap, "
             "<strong>Download</strong> under it. Then open <strong>Notepad</strong>, type <strong>Photo by Sam Bell</strong> and save the note in "
             "Documents with the name <strong>Credit</strong>.</p>",
             browser("openpics.example"),
             [("web_download", {"file": "tomato-basket"}), ("open", {"app": "notepad"}), ("note_type", {"text": "Photo by Sam Bell"}),
              ("note_save_as", {"path": "Documents/Credit"})],
             [check("is", "The tomato picture is in Downloads", "Download the tomato basket.", what="web.downloads", has="tomato-basket"),
              check("file", "The credit is saved in Documents", "Save a note called Credit in Documents that names Sam Bell.", path="Documents/Credit.txt", has="Sam Bell")],
             ["Download the tomato basket.", "Open Notepad from Start.", "Type Photo by Sam Bell.", "Choose Save as.", "Choose Documents, type Credit and save."],
             "The maker's name is written under the picture."),
        quiz("You find a lovely photo online with no licence written beside it. What should you do?",
             ["Ask the owner before you use it", "Use it, since no rule is shown there", "Use it and write your own name under it", "Cut off the edges and use it as new"],
             "Copyright is usually automatic, so a missing notice does not make a picture free to use."),
        learn("What you know now", "<p>You can be kind, guard your time and treat other people's work fairly.</p>",
              remember=["Think before you post, as copies can stay.", "Block, report and tell someone you trust.",
                        "Check the licence, and give credit."]),
    ),
    lesson("computer-section-9-quiz-and-project", "Section 9 Quiz and Project", "Check what you know, then get ready for the open day.",
        quiz("A form marks a box as optional. What does this mean?",
             ["You may leave the box empty", "You must fill it in to send it", "It has been filled in for you", "It costs extra if you use it"],
             "Optional boxes are your choice. Give only what is needed."),
        quiz("Which way to pay a shop is the hardest to get back if things go wrong?",
             ["A direct bank transfer to them", "A payment made with a credit card", "A payment made with a debit card", "A trusted online payment service"],
             "A bank transfer is very hard to reverse. Cards and payment services may offer ways to claim."),
        quiz("A text asks for a small fee to deliver a parcel and gives a link. What should you do?",
             ["Check on the company's own website", "Tap the link and pay the fee quickly", "Reply and ask if the text is genuine", "Send it to friends so they can decide"],
             "Surprise fee texts are a common scam. Reach the company your own way."),
        quiz("In a video call, which choice keeps your email private while you show a list?",
             ["Share only the window with the list", "Share the whole screen for everyone", "Turn your camera off and talk about it", "Blur your background before you share"],
             "Sharing one window shows that app only. Blur changes the camera picture, not the screen share."),
        quiz("A picture's licence says free to use with credit. What should you do when you use it?",
             ["Name the person who made it", "Say that you took it yourself", "Remove the licence words first", "Pay whoever asks you online"],
             "Credit means naming the maker, as the licence asks."),
        task("Project: ready for the open day", warn("Use only the made-up details and Tess's practice card. Never type your own.")
             + "<p>Click, or tap, your way through three jobs for Tess's open day, using the practice PC.</p>"
             + steps("Buy <strong>2 packets of tomato seeds</strong> from seedshop.example, to collect, with her practice card. Do not save the card.",
                     "Download the sunflower picture that she may use from openpics.example.",
                     "Email it to <strong>ivan@greenlane.example</strong> with the subject <strong>Poster</strong>. Attach it, and type this message: <strong>Photo by Ana Reyes</strong>."),
             browser("start.example"),
             [go("seedshop.example"), add_to_basket("tomato-seeds", 2), link("seedshop.example/checkout"), order("collect"),
              go("openpics.example"), ("web_download", {"file": "sunflower-field"}), ("open", {"app": "mail"}),
              ("mail_send", {"to": "ivan@greenlane.example", "subject": "Poster", "body": "Photo by Ana Reyes", "attach": "Downloads/sunflower-field.jpg"})],
             [check("is", "The seeds are ordered to collect", "Order 2 tomato seeds to collect. The total is £6.00.", what="web.orders[delivery=collect].total", is_=6),
              check("is", "The card was not saved", "Leave the box for saving the card empty.", what="web.orders[delivery=collect].save_card", is_=False),
              check("is", "The picture is in Downloads", "Download the sunflower field from openpics.example.", what="web.downloads", has="sunflower-field"),
              check("is", "Ivan has the picture", "Send the email to Ivan with the sunflower file attached.", what="sent[to=ivan@greenlane.example].attach", is_="Downloads/sunflower-field.jpg"),
              check("is", "The maker is credited", "Name the maker in the message: Photo by Ana Reyes.", what="sent[to=ivan@greenlane.example].body", has="Ana Reyes")],
             ["Open seedshop.example and add 2 tomato seeds.", "Go to checkout, choose collect and the practice card, and place the order.",
              "Open openpics.example and download the sunflower field.", "Open Mail and choose New email.", "Enter Ivan's address and the subject Poster.",
              "Type Photo by Ana Reyes as the message.", "Attach sunflower-field.jpg and send."],
             "Do one job at a time: shop, picture, then email.", project=True),
        learn("What you know now", "<p>You can join, buy, pay, call and share online with care. Well done.</p>"
              "<p>Want more? The <a href=\"../windows-course/index.html\">Windows 11 course</a> goes further with email, the web and staying safe.</p>",
              remember=["Give only what is needed and read every tick.", "Check the shop, the total and the way you pay.",
                        "Be kind, and credit the maker."]),
    ),
]

if __name__ == "__main__":
    write(9, L)
