"""Computer Basics (Beginner), Section 6: Get Online. See computer_course_lib.py."""
from computer_course_lib import *

# The pictures of this section: file name in images/computer-course/ -> drawing brief. Own drawings only, 640x480, text 20px or more,
# no real logos, no arrows through boxes, no text on lines. "section-6" is the brief for the 480x340 section picture.
PICTURES = {
    "path-to-the-internet.svg": "Four things in a row, left to right, each with its name below: a laptop 'Your PC', a small box with two aerials "
        "'Router', a building with a cable 'Provider', and a globe 'Internet'. Curved radio waves between the laptop and the router, labelled 'Wi-Fi'. "
        "Plain solid lines join the router, building and globe.",
    "browser-parts.svg": "One large browser window with a simple garden page in it. Across the top: a back arrow, a circle arrow, a long address "
        "box showing 'greenlane.example' and a star. Short labels outside the window, each joined by a short straight line: 'Back', 'Refresh', "
        "'Address bar', 'Favourite'. A blue underlined line in the page, labelled 'Link'.",
    "results-page.svg": "A browser window with a search box holding the words 'bus times' and three results below it, each drawn as a title bar and "
        "two plain grey lines. The first has a small tag 'Sponsored' and a border. Beside the window, short captions: 'An advert' next to the first "
        "and 'Other results' next to the rest.",
    "four-questions.svg": "A sheet with a web page sketch in the middle and a magnifying glass over it. Four round cards around it, none touching "
        "the sheet: 'Who wrote it?' (person), 'When?' (calendar), 'Why?' (question mark), 'Who agrees?' (two small pages).",
    "parts-of-an-email.svg": "A large open email form with four boxes from top to bottom: 'To' holding 'ivan@greenlane.example', 'Cc' empty, "
        "'Subject' holding 'Beans', and a message box with three plain lines. Below, a paper clip beside a small sheet, labelled 'Attachment'. "
        "A button labelled 'Send'.",
    "router-restart.svg": "Three numbered pictures in a row: '1 Unplug' (a plug pulled out of a socket), '2 Wait 30 seconds' (a clock), "
        "'3 Plug in' (a router with its small lights on). A short line below: 'Then wait a little'.",
    "section-6": "Section picture, 480x340: a laptop on a garden shed table showing a simple page with a sunflower, a router with small lights on "
        "a shelf, curved radio waves between them and a paper envelope floating near the window. No words needed.",
}

BROWSER = {"open": [["browser", {}]]}
MAIL = {"open": [["mail", {}]]}
NO_WIFI = {"set": {"wifi": False}, "state": {"net": {"last": None}}}
JOIN = [("set", {"key": "wifi", "value": True}), ("wifi_join", {"name": "Green-Lane-Home", "pass": "sunflower88"})]
PLANT_LIST = "Documents/Garden/Plant list.txt"


def go(to):
    return ("web_link", {"to": to})


def address(page):
    return ("open", {"app": "browser", "page": page})


L = [
    lesson("what-is-the-internet", "What Is the Internet?", "Find out how a PC reaches the internet, and join a Wi-Fi network.",
        learn("Computers that talk", "<p>Tess wants to see bus times and write to Ivan from her new PC. For that she needs the "
              "<strong>internet</strong>. It joins computers all over the world.</p><!--term-->"
              "<p>You use it in many ways. Web pages are one way. Email is another. Video calls are a third.</p>"
              "<p>Without the internet, Tess can still write notes and look at photos saved on the PC.</p>",
              terms=[term("Internet", "The huge network that joins computers all over the world.")]),
        learn("The path from your home", "<p>A <strong>router</strong> is a small box that joins your devices to the internet. "
              "<strong>Wi-Fi</strong> is the wireless link between your device and the router.</p><!--term--><!--term-->"
              "<p>An <strong>internet provider</strong> is the company you pay for the connection. Its line or signal reaches your router.</p><!--term-->",
              terms=[term("Router", "A box that joins your devices to the internet."),
                     term("Wi-Fi", "A wireless link between a device and a router."),
                     term("Internet provider", "The company you pay for your internet connection.")],
              image=pic("path-to-the-internet.svg", "A PC linked by Wi-Fi to a router, then to an internet provider and the internet.")),
        learn("Mobile data", "<p>Phones can also reach the internet through the phone network. This is called <strong>mobile data</strong>. "
              "It works away from home, where there is a signal.</p><!--term-->"
              "<p>A phone plan may limit how much data you can use. Videos use a lot of it.</p>"
              "<p>A laptop can often borrow a phone's connection. This is called a <strong>hotspot</strong>, and it uses the phone's data.</p>",
              terms=[term("Mobile data", "Internet that comes through the phone network.")]),
        learn("Try it: see the networks", "<p>Have a look around. This is a practice PC, so nothing here changes your own connection.</p>"
              + steps("Click, or tap, the network, sound and battery symbols beside the clock.", "Choose the small arrow beside Wi-Fi.",
                      "Read the list of networks. A lock sign means a password is needed."),
              win={}),
        task("Your turn: join Tess's Wi-Fi", "<p>Wi-Fi is off on Tess's PC, so she cannot get online. Click, or tap, the symbols beside the "
             "clock to begin. Turn Wi-Fi on and join her home network, <strong>Green-Lane-Home</strong>.</p>"
             "<p>Its made-up practice password is <strong>sunflower88</strong>.</p>",
             NO_WIFI, JOIN,
             [check("is", "Wi-Fi is turned on", "Open the panel beside the clock and switch Wi-Fi on.", what="set.wifi", is_=True),
              check("is", "Tess's home network is joined", "Choose Green-Lane-Home in the list, then type its password.", what="net.wifi", is_="Green-Lane-Home"),
              check("is", "The PC is online", "Check that the list says Connected.", what="net.online", is_=True)],
             ["Open the panel beside the clock.", "Turn on Wi-Fi.", "Choose the arrow beside Wi-Fi.", "Choose Green-Lane-Home.",
              "Type sunflower88.", "Choose Connect."],
             "The network symbol sits near the clock, on the bar at the bottom."),
        learn("Public Wi-Fi", "<p>Cafes and libraries often offer Wi-Fi to visitors. It is usually safe today, because most websites "
              "<strong>encrypt</strong>, or scramble, what you send.</p>"
              "<p>Scrambling does not make a website honest. A scammer can run one too.</p>"
              + bullets("Ask staff for the exact network name, as copycat networks exist.",
                        "If you are not sure, use mobile data for banking.")),
        task("Your turn: who does what?", "<p>Ivan keeps mixing up the words. Click, or tap, a card, then choose the box that fits it.</p>",
             {"lab": "match",
              "boxes": [{"id": "router", "label": "Router"}, {"id": "provider", "label": "Internet provider"},
                        {"id": "wifi", "label": "Wi-Fi"}, {"id": "mobile", "label": "Mobile data"}],
              "cards": [{"id": "box", "label": "The small box on Tess's shelf", "box": "router", "why": "The box in the home is the router."},
                        {"id": "bill", "label": "The company Tess pays each month", "box": "provider", "why": "A company that sells a connection is a provider."},
                        {"id": "air", "label": "The wireless link from PC to router", "box": "wifi", "why": "The wireless link to the router is Wi-Fi."},
                        {"id": "bus", "label": "Internet on a phone at the bus stop, through the phone network", "box": "mobile",
                         "why": "Through the phone network means mobile data."}]},
             [("put", {"card": c, "box": b}) for c, b in [("box", "router"), ("bill", "provider"), ("air", "wifi"), ("bus", "mobile")]],
             [check("is", "All four cards are matched", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
             ["Put the small box in Router.", "Put the company in Internet provider.", "Put the wireless link in Wi-Fi.",
              "Put the bus stop card in Mobile data."],
             "One is a box, one is a company and two are kinds of connection."),
        quiz("Tess is in a cafe. How can she be sure she joins the right Wi-Fi?",
             ["Ask the staff for the exact network name", "Pick the network with the strongest signal", "Choose any network that has no password", "Join the first network shown in the list"],
             "Copycat networks can have names that look right. The staff know the real one."),
        learn("What you know now", "<p>You know how a home PC reaches the internet, and you have joined a network yourself.</p>",
              remember=["A router joins your home to your provider's connection.", "Wi-Fi is the wireless link to the router.",
                        "On public Wi-Fi, check the network name with staff."]),
    ),
    lesson("use-a-web-browser", "Use a Web Browser", "Open web pages, follow links, go back and save a favourite.",
        learn("Browsers and websites", "<p>A <strong>browser</strong> is the app that shows web pages. Edge, Chrome, Firefox and Safari "
              "are browsers.</p><!--term--><p>A <strong>web page</strong> is one screen of words and pictures, though you may need to scroll "
              "to see it all. A <strong>website</strong> is a set of pages that belong together.</p><!--term-->",
              terms=[term("Browser", "The app that shows web pages."),
                     term("Website", "A set of web pages that belong together.", "greenlane.example")]),
        learn("The parts of a browser", "<p>The <strong>address bar</strong> near the top shows where you are. You can type an address there.</p><!--term-->"
              "<p>A <strong>link</strong> is words or a picture that opens another page when you choose it. <strong>Back</strong> returns to the "
              "last page. <strong>Refresh</strong> loads this page again.</p><!--term-->",
              terms=[term("Address bar", "The box that shows the address of the page you are on."),
                     term("Link", "Words or a picture that opens another page.", "Open day")],
              image=pic("browser-parts.svg", "A browser window with Back, Refresh, the address bar, a favourite star and a link labelled.")),
        learn("Tabs and favourites", "<p>Most browsers have <strong>tabs</strong>. Each tab holds one page, so you can keep several open and "
              "switch between them. The practice PC shows one page at a time.</p>"
              "<p>A <strong>favourite</strong>, also called a bookmark, saves an address so that you can return to it. It often has a star symbol.</p><!--term-->",
              terms=[term("Favourite", "A saved address, so you can return to a page.", "Also called a bookmark")]),
        learn("Read the address", "<p><strong>https</strong> at the start of an address, or a lock symbol, means the connection is scrambled. "
              "It does <strong>not</strong> prove the site is honest. Scam sites can have it too. Some browsers no longer show a lock.</p>"
              "<p>A false site can copy a real one and use an address that looks almost the same. Read each letter with care.</p>"),
        task("Your turn: the open day", "<p>Ivan asks what happens at the open day. The browser is open. Click, or tap, "
             "<strong>Green Lane Garden</strong> under Favourites, then follow a link to the open day page.</p>",
             BROWSER, [go("greenlane.example"), go("greenlane.example/open-day")],
             [check("did", "The garden website was opened from a link", "Choose Green Lane Garden on the start page.", act="web_link", args={"to": "greenlane.example"}),
              check("is", "The open day page is showing", "On the garden's page, choose the open day link.", what="web.page", is_="greenlane.example/open-day")],
             ["Choose Green Lane Garden.", "Choose the open day link."],
             "Links are the words you can choose. Look for one about the open day."),
        task("Your turn: look, then go back", "<p>Tess wants a quick look at what is planted. Click, or tap, "
             "<strong>Green Lane Garden</strong>, open the <strong>Plants</strong> page, then use the <strong>Back</strong> arrow to return.</p>",
             BROWSER, [go("greenlane.example"), go("greenlane.example/plants"), ("web_back", {})],
             [check("did", "The Plants page was opened", "Choose Plants near the top of the garden site.", act="web_link", args={"to": "greenlane.example/plants"}),
              check("did", "The Back arrow was used", "Use the arrow that points left, beside the address bar.", act="web_back"),
              check("is", "You are on the garden's home page again", "Go back one page from Plants.", what="web.page", is_="greenlane.example")],
             ["Choose Green Lane Garden.", "Choose Plants.", "Press the Back arrow."],
             "Back takes you to the page you saw just before."),
        task("Your turn: keep the bus times", "<p>Tess checks the bus often. Click, or tap, the address bar. Type <strong>bus-times.example</strong> "
             "and choose <strong>Go</strong>. Then save the page as a favourite.</p>",
             BROWSER, [address("bus-times.example"), ("web_fav", {})],
             [check("is", "The bus times page is showing", "Type the address exactly, with the dash and the dot, then choose Go.", what="web.page", is_="bus-times.example"),
              check("is", "The page is saved as a favourite", "Use the button with the star.", what="web.favs", has="bus-times.example")],
             ["Choose the address bar.", "Type bus-times.example.", "Choose Go.", "Choose Add to favourites."],
             "The star button is near the address bar."),
        fill("Choose the right word for each gap.",
             ["To return to the page you saw before, choose [[Back]].", "To load the same page again, choose [[Refresh]].",
              "To save an address for later, add it to your [[favourites]]."],
             ["Router", "Wi-Fi"], "Back returns, Refresh loads again and favourites keep addresses."),
        quiz("A page has a lock symbol beside its address. What does that tell you?",
             ["The connection is scrambled, but check the site", "The site is honest, so you can safely pay there", "The page was checked and every fact is true", "The website belongs to a well known company"],
             "A lock is about the connection. It says nothing about whether the people running the site are honest."),
        learn("What you know now", "<p>You can find your way round web pages and get back again if you take a wrong turn.</p>",
              remember=["The address bar shows where you are.", "Links open pages. Back returns.", "A lock does not prove a site is honest."]),
    ),
    lesson("search-the-web", "Search the Web", "Choose good search words, read the results and spot adverts.",
        learn("When you do not know the address", "<p>A <strong>search engine</strong> lists web pages that match your words. Type the words "
              "in a search box, or often in the address bar.</p><!--term-->"
              "<p>You do not need a full question. A few clear words work well, such as <em>water tomato plants</em>.</p>"
              "<p>The pages it lists are called <strong>results</strong>.</p><!--term-->",
              terms=[term("Search engine", "A website that lists pages matching your words."),
                     term("Result", "One page in the list that a search gives you.")]),
        learn("Better words, better results", "<p>If the results are not helpful, change the words.</p>"
              + bullets("Name the thing: <em>bus 12</em>, not <em>travel</em>.", "Add a place: <em>library opening hours</em> and your town.",
                        "Add a year when the date matters.", "Try fewer or simpler words if nothing good appears.")
              + "<p>Check your spelling too, especially names of places.</p>"),
        learn("Sponsored results are adverts", "<p>Some results are paid for. They are marked <strong>Sponsored</strong> or <strong>Ad</strong> "
              "and often sit at the top.</p><!--term--><p>An advert is not always bad. It is not always the best either. Someone paid for that "
              "place, and some adverts are scams.</p><p>Read the label and the address before you choose. The top result is not always the right one.</p>",
              terms=[term("Sponsored", "A label for a result that someone paid to show you.")],
              image=pic("results-page.svg", "A page of search results with the first one marked Sponsored and two others below.")),
        learn("Check before you choose", "<p>Look at three things in each result.</p>"
              + steps("<strong>Title:</strong> does it answer your question?", "<strong>Address:</strong> is it who you expect?",
                      "<strong>Short text:</strong> does it sound calm and useful?")
              + "<p>Be careful with loud promises, a countdown or prices that seem far too low. Press Back if a page feels wrong.</p>"),
        task("Your turn: find the bus", "<p>Ivan is coming by bus. Click, or tap, the search box. Search for <strong>bus times</strong>, "
             "then open the result with the times for bus 12.</p>",
             BROWSER, [("web_search", {"text": "bus times"}), go("bus-times.example")],
             [check("did", "You made a search", "Type a few words in the search box and choose Search.", act="web_search"),
              check("is", "The bus 12 times are showing", "Read the titles and choose the one about bus 12, not the coach advert.", what="web.page", is_="bus-times.example")],
             ["Choose the search box.", "Type bus times.", "Choose Search.", "Choose the Bus 12 result."],
             "The first result is an advert for coaches."),
        task("Your turn: skip the advert", "<p>Tess needs bean seeds. Click, or tap, the search box and search for <strong>seed shop</strong>. "
             "Open the <strong>Seed Shop</strong> result. Do not choose the sponsored sale.</p>",
             BROWSER, [("web_search", {"text": "seed shop"}), go("seedshop.example")],
             [check("did", "You searched for seeds", "Type seed shop in the search box.", act="web_search"),
              check("is", "The Seed Shop is open", "If you opened a different page, press Back and read the titles again.", what="web.page", is_="seedshop.example")],
             ["Choose the search box.", "Type seed shop.", "Choose Search.", "Choose Seed Shop: seeds and garden tools."],
             "Look for the Sponsored label and pass over that one."),
        quiz("What does the word Sponsored beside a result mean?",
             ["Someone paid for it to be shown to you", "Experts have checked that it is correct", "It is the most popular page on the topic", "Your browser saved it from an earlier visit"],
             "Sponsored results are adverts. Paying for a place does not prove that a page is good or true."),
        learn("What you know now", "<p>You can search with a few words and choose a result with your eyes open.</p>",
              remember=["Use a few clear words.", "Sponsored means someone paid.", "Read the title and address before you choose."]),
    ),
    lesson("can-you-trust-it", "Can You Trust It?", "Ask who, when and why, and check important facts twice.",
        learn("Anyone can publish", "<p>Anyone can make a web page. Some pages are careful and correct. Others are out of date, mistaken or "
              "made to sell something.</p><p>A smart design proves nothing. Criminals can use AI to make pages that look polished.</p>"
              "<p>So before Tess follows advice about her plants, she asks a few questions.</p>"),
        learn("Four questions", "<p>Ask these about any page that matters to you.</p>"
              + bullets("<strong>Who</strong> wrote it? Is there a name and a job?", "<strong>When</strong> was it written or updated?",
                        "<strong>Why</strong> is it there: to inform you, or to sell to you?", "Does a <strong>second</strong> trusted site agree?")
              + "<p>The places a writer got facts from are called <strong>sources</strong>. Good pages often name them.</p><!--term-->",
              terms=[term("Source", "Where a fact comes from.", "A named expert or a study")],
              image=pic("four-questions.svg", "Four questions around a web page: who wrote it, when, why and who agrees.")),
        task("Your turn: two tomato pages", "<p>Tess asks how to water tomatoes. Click, or tap, the search box and search for "
             "<strong>water tomatoes</strong>.</p>"
             + steps("Open the sponsored result and read it. Press Back.", "Open the Grow Guide result. Look for a name and a date.",
                     "When it asks about cookies, choose <strong>Reject all</strong>.")
             + "<p>Cookies are small files a website saves to remember things about your visit.</p>",
             BROWSER, [("web_search", {"text": "water tomatoes"}), go("miracle-tomato.example"), ("web_back", {}),
                       go("growguide.example/tomatoes"), ("web_cookies", {"choice": "reject"})],
             [check("is", "You looked at the sponsored page", "Search for water tomatoes and open the result marked Sponsored.", what="web.seen", has="miracle-tomato.example"),
              check("is", "You are reading the Grow Guide page", "Go back to the results and choose How to water tomatoes.", what="web.page", is_="growguide.example/tomatoes"),
              check("is", "The extra cookies are refused", "On the cookie question, choose Reject all.", what="web.cookies", is_={"growguide.example": "reject"})],
             ["Search for water tomatoes.", "Open the sponsored result.", "Press Back.", "Open How to water tomatoes.", "Choose Reject all."],
             "One page shouts. The other names its writer."),
        task("Your turn: good sign or warning?", "<p>Help Ivan judge what you have both read. Click, or tap, a card, then choose its box.</p>",
             {"lab": "match",
              "boxes": [{"id": "good", "label": "Good sign"}, {"id": "care", "label": "Warning sign"}],
              "cards": [{"id": "name", "label": "A writer's name and job", "box": "good", "why": "You can see who is giving the advice."},
                        {"id": "date", "label": "The date it was updated", "box": "good", "why": "A date helps you judge if it is still right."},
                        {"id": "src", "label": "Sources are listed", "box": "good", "why": "Named sources can be checked."},
                        {"id": "loud", "label": "A secret they hide from you", "box": "care", "why": "Shouting about secrets is meant to excite, not inform."},
                        {"id": "noname", "label": "No writer and no date", "box": "care", "why": "You cannot tell who said it or when."},
                        {"id": "buy", "label": "Giant results if you buy now", "box": "care", "why": "Big promises tied to a sale need proof."}]},
             [("put", {"card": c, "box": b}) for c, b in [("name", "good"), ("date", "good"), ("src", "good"), ("loud", "care"), ("noname", "care"), ("buy", "care")]],
             [check("is", "All the signs are sorted", "Place the cards that are left. A wrong box tells you why.", what="done", is_=True)],
             ["Put the name, date and sources in Good sign.", "Put the other three cards in Warning sign."],
             "Ask who, when and why."),
        learn("Answers from AI", "<p>Some searches show an answer written by <strong>AI</strong>, which means artificial intelligence. "
              "It is software that puts an answer together from what it has learned.</p><!--term-->"
              "<p>It can be wrong, even when it sounds sure. Open the links to its sources. For anything important, check in a second place.</p>",
              terms=[term("AI answer", "A reply that a computer program writes. It can contain mistakes.")]),
        learn("When it matters most", "<p>A wrong tip about a film does little harm. A wrong tip about health, money or safety can do real harm.</p>"
              "<p>For those, look for an official or expert source, and ask a person who knows. A doctor, a bank or a trusted friend may help.</p>"
              "<p>If you already followed bad advice, stop and ask for help. Many people are fooled by polished pages.</p>"),
        quiz("A search shows an AI answer about how to treat a sick plant. What is the sensible next step?",
             ["Open its sources and check a second place", "Follow it at once, as AI reads every website", "Ignore it, because AI is wrong every single time", "Trust it if the writing sounds very confident"],
             "AI answers can be right or wrong. Checking the sources tells you more than the confident tone does."),
        learn("What you know now", "<p>You can weigh up a page before you act on what it says.</p>",
              remember=["Ask who, when and why.", "Check important facts in a second place.", "A confident or smart look proves nothing."]),
    ),
    lesson("send-an-email", "Send an Email", "Read, reply, write a new email and attach a file.",
        learn("Email addresses", "<p><strong>Email</strong> is a message sent over the internet. Each person has an address, such as "
              "<em>ivan@greenlane.example</em>.</p><!--term--><p>It has a name, then the @ sign, then a domain, which shows where the mail goes. "
              "There are no spaces.</p><p>One wrong letter can send your message to a stranger, or nowhere.</p>",
              terms=[term("Email", "A message sent from one address to another over the internet.")]),
        learn("The parts of an email", "<p><strong>To</strong> is who the email is for. <strong>Cc</strong> is for people who get a copy, and "
              "everyone can see their addresses.</p><p>Most short emails only need To.</p><p>The <strong>Subject</strong> is a short title.</p>"
              "<p>A file sent with an email is an <strong>attachment</strong>.</p><!--term--><!--term-->",
              terms=[term("Subject", "A short title that says what an email is about."),
                     term("Attachment", "A file sent along with an email.", "A photo or a list")],
              image=pic("parts-of-an-email.svg", "An email with To, Cc, Subject, a message, an attachment and a Send button.")),
        learn("Before you send or open", warn("Do not open a link or attachment that you did not expect. An email that seems to be from a friend "
                                              "may not be. If it is a surprise, ask them another way.")
              + "<p><strong>Reply</strong> answers the sender. <strong>Reply all</strong> answers everyone, so think before you use it.</p>"
              "<p>Check the address before you choose <strong>Send</strong>. A sent email usually cannot be taken back.</p>"),
        task("Your turn: answer Ivan", "<p>Ivan has asked about the beans. The Mail app is open. Click, or tap, his email and read it. "
             "Then choose <strong>Reply</strong>, write a short answer and send it.</p>",
             MAIL, [("mail_open", {"id": "m1"}), ("mail_reply", {"id": "m1", "body": "Yes, I can water them on Monday."})],
             [check("did", "You opened Ivan's email", "Choose the email called Watering.", act="mail_open", args={"id": "m1"}),
              check("is", "Your reply to Ivan is sent", "Open his email, choose Reply, type a message and choose Send.", what="sent[re=m1].to", is_="ivan@greenlane.example")],
             ["Choose Ivan's email.", "Choose Reply.", "Type a short answer.", "Choose Send."],
             "Reply fills in the address for you."),
        task("Your turn: ask the library", "<p>Tess wants to know if the library opens on Saturday. Click, or tap, <strong>New email</strong>. "
             "Send a new email to <strong>library@citylibrary.example</strong> with a subject and a polite question.</p>",
             MAIL, [("mail_send", {"to": "library@citylibrary.example", "subject": "Saturday opening", "body": "Hello, are you open on Saturday? Thank you, Tess"})],
             [check("is", "An email to the library is sent", "Choose New email. Fill in To, Subject and the message, then send.",
                    what="sent[to=library@citylibrary.example].to", is_="library@citylibrary.example")],
             ["Choose New email.", "Choose the library address.", "Type a subject.", "Type your question.", "Choose Send."],
             "You can choose the address under the To box."),
        task("Your turn: send the plant list", "<p>Ivan wants the list of what is planted. Click, or tap, <strong>New email</strong> and write "
             "to <strong>ivan@greenlane.example</strong>. Attach the file <strong>Plant list</strong> from the Garden folder, then send.</p>",
             MAIL, [("mail_send", {"to": "ivan@greenlane.example", "subject": "Plant list", "body": "Here is the list of what we planted.", "attach": PLANT_LIST})],
             [check("is", "An email to Ivan is sent", "Write to ivan@greenlane.example with a subject and a message.",
                    what="sent[to=ivan@greenlane.example].to", is_="ivan@greenlane.example"),
              check("is", "The plant list is attached", "Before you send, choose Attach a file and pick Plant list.",
                    what="sent[to=ivan@greenlane.example].attach", is_=PLANT_LIST)],
             ["Choose New email.", "Choose Ivan's address.", "Type a subject and a message.", "Choose Attach a file.",
              "Pick Plant list and choose Attach.", "Choose Send."],
             "Attach the file before you press Send."),
        fill("Choose the right word for each gap.",
             ["The address of the person it is for goes in [[To]].", "A short title goes in [[Subject]].",
              "A file sent with the email is an [[attachment]]."],
             ["Refresh", "Router"], "To, Subject and attachment are three parts you will use often."),
        quiz("An email from a friend has a file that you did not expect. What should you do?",
             ["Ask your friend another way before opening", "Open it quickly, since you know the sender", "Forward it to others to see what they think", "Reply with your password to prove it is you"],
             "A surprise file may not really come from your friend. A call or a chat in person is a safe way to check."),
        learn("What you know now", "<p>You can read, answer and write emails, and send a file along with one.</p>",
              remember=["Check the address before you send.", "Give every email a subject.", "Ask about surprise links or files another way."]),
    ),
    lesson("no-internet", "Something Went Wrong?", "Fix airplane mode, Wi-Fi, a wrong address and a stuck router.",
        learn("Find where the fault is", "<p>When a page will not load, check one thing at a time.</p>"
              + steps("Is <strong>airplane mode</strong> off? It turns wireless links off.", "Is <strong>Wi-Fi</strong> on and joined?",
                      "Is the <strong>address</strong> spelled correctly?", "Does <strong>another site</strong> work?",
                      "Does <strong>another device</strong> on the same Wi-Fi work?")
              + "<p>If another device connects, the fault is probably on your PC. If none do, look at the router.</p><!--term-->",
              terms=[term("Airplane mode", "A switch that turns off a device's wireless links.")]),
        task("Fault 1: no internet after a trip", "<p>Tess used the laptop on a plane and now nothing loads. Click, or tap, the symbols beside "
             "the clock. Find what is still switched on, and turn it off.</p>"
             "<p>You can also find it in Settings, under <strong>Network &amp; internet</strong>.</p>",
             {"set": {"airplane": True}, "open": [["browser", {}]]}, [("set", {"key": "airplane", "value": False})],
             [check("is", "Airplane mode is off", "Look for the switch with a plane on it.", what="set.airplane", is_=False),
              check("is", "The PC is online again", "Turn airplane mode off and wait for Wi-Fi to join.", what="net.online", is_=True)],
             ["Open the panel beside the clock.", "Turn off Airplane mode."], "Look for the plane."),
        task("Fault 2: Wi-Fi is off", "<p>Ivan switched something off by accident, and the browser says <strong>No internet</strong>. "
             "Click, or tap, the symbols beside the clock and put it right.</p>",
             {"set": {"wifi": False}, "open": [["browser", {}]]}, [("set", {"key": "wifi", "value": True})],
             [check("is", "The PC is online again", "Switch Wi-Fi back on. The PC rejoins the home network.", what="net.online", is_=True)],
             ["Open the panel beside the clock.", "Turn on Wi-Fi."], "One switch is off."),
        task("Fault 3: page not found", "<p>Tess typed the open day address and got <strong>Page not found</strong>. Click, or tap, the address "
             "bar and compare it, letter by letter, with <strong>greenlane.example/open-day</strong>. Correct it and choose Go.</p>",
             {"open": [["browser", {"page": "greenlane.exmaple/open-day"}]]}, [address("greenlane.example/open-day")],
             [check("is", "The open day page has loaded", "Check the letters in the word example, then choose Go.", what="web.page", is_="greenlane.example/open-day")],
             ["Choose the address bar.", "Type greenlane.example/open-day.", "Choose Go."], "Two letters have swapped places."),
        learn("Restarting a router", warn("Ask whoever owns the router first. Everyone on that Wi-Fi will be cut off for a while. "
                                          "Do not press any tiny reset button, as that wipes its settings.")
              + steps("Unplug the router's power.", "Wait at least 30 seconds.", "Plug it back in.", "Give it a few minutes to start.")
              + "<p>Some routers have a backup battery, so their lights may stay on when unplugged.</p>",
              image=pic("router-restart.svg", "Three steps: unplug the router, wait 30 seconds, then plug it in again.")),
        task("Fault 4: joined, but no internet", "<p>Tess's PC is joined to Wi-Fi, but no page loads. She owns the router and says you may restart "
             "it. Click, or tap, <strong>Start</strong> and open <strong>Settings</strong>, then <strong>Network &amp; internet</strong>, then <strong>Wi-Fi</strong> with <strong>Networks and passwords</strong> below it.</p>"
             "<p>The practice PC has a <strong>Restart router</strong> button. At home, you would use the plug.</p>",
             {"state": {"net": {"router": "down"}}, "open": [["browser", {}]]},
             [("open", {"app": "settings", "page": "network"}), ("router_restart", {})],
             [check("did", "The router was restarted", "In Settings, open Network & internet, then Wi-Fi, and choose Restart router.", act="router_restart"),
              check("is", "The internet is back", "Restart the router, then look at the browser again.", what="net.online", is_=True)],
             ["Open Start.", "Open Settings.", "Choose Network & internet.", "Choose Wi-Fi, Networks and passwords.", "Choose Restart router."],
             "The button is on the network page of Settings."),
        task("Your turn: what is the likely cause?", "<p>Ivan keeps a list of past problems. Click, or tap, a card, then choose where the fault probably was.</p>",
             {"lab": "match",
              "boxes": [{"id": "pc", "label": "This PC"}, {"id": "router", "label": "Router or provider"}, {"id": "site", "label": "That one website"}],
              "cards": [{"id": "phone", "label": "The phone is online, but the PC is not", "box": "pc", "why": "Another device connects, so look at the PC."},
                        {"id": "plane", "label": "Airplane mode is showing on the PC", "box": "pc", "why": "Airplane mode is a setting on the PC."},
                        {"id": "all", "label": "No device in the house can connect", "box": "router", "why": "When every device fails, look at the router or the provider."},
                        {"id": "one", "label": "One site fails and all others load", "box": "site", "why": "That site is probably down. Try later."}]},
             [("put", {"card": c, "box": b}) for c, b in [("phone", "pc"), ("plane", "pc"), ("all", "router"), ("one", "site")]],
             [check("is", "All four problems are placed", "Think about what still works in each story.", what="done", is_=True)],
             ["Put the phone and airplane cards in This PC.", "Put the whole house card in Router or provider.", "Put the single site card in That one website."],
             "Ask what still works."),
        quiz("Every website loads except one. What should you do?",
             ["Check the address, then try that site later", "Restart the router several times in a row", "Reset the whole PC to how it was when new", "Buy a new plan from your internet provider"],
             "If other sites load, your connection works. A wrong address or a problem at that site is the likely cause."),
        learn("Still stuck?", "<p>You can ask Windows to <strong>forget</strong> the network and then join it again. Make sure you have the password first.</p>"
              "<p>Windows also has a network troubleshooter, a tool that looks for faults. If nothing works, contact your internet provider. "
              "Tell them what you tried and what the router lights show.</p>"),
        learn("What you know now", "<p>You can track down a lost connection calmly, starting with the quickest checks.</p>",
              remember=["Check airplane mode, Wi-Fi and the address.", "See what still works: other sites and other devices.",
                        "Ask the owner before you restart a router."]),
    ),
    lesson("computer-section-6-quiz-and-project", "Section 6 Quiz and Project", "Check what you know, then get Tess online and helping a friend.",
        quiz("What does a router do in a home?",
             ["It joins your devices to the internet", "It saves your photos when the PC is off", "It shows web pages on the screen for you", "It stops every advert from reaching you"],
             "Devices link to the router, often by Wi-Fi, and the router links to your provider's connection."),
        quiz("Which of these is a web browser?",
             ["The app that shows you web pages", "The box that sends out the Wi-Fi", "The company that sells you internet", "The list of pages a search gives you"],
             "Edge, Chrome, Firefox and Safari are all browsers."),
        quiz("The first search result is marked Sponsored. What is the wise thing to do?",
             ["Read it and the others before choosing", "Choose it, because the top one is the best", "Never use that search engine ever again", "Type your details into it to see more"],
             "Sponsored means paid for. Compare titles and addresses before you choose."),
        quiz("Which page about plant care gives you the most reason to trust it?",
             ["One with a named expert, a date and sources", "One with bright colours and very big letters", "One promising amazing results within a day", "One with no writer but hundreds of adverts"],
             "You can check a named writer, a date and sources. Looks and promises prove nothing."),
        quiz("What is the Cc box for in an email?",
             ["People who get a copy that everyone can see", "The short title that says what it is about", "A file such as a photo sent with the email", "A secret place to type your own password"],
             "Everyone who receives the email can see the addresses in Cc."),
        quiz("Your PC shows no internet, but your phone works on the same Wi-Fi. Where do you look first?",
             ["At the settings on the PC itself", "At the lights on your phone's case", "At the website of your library", "At the power lead of your printer"],
             "The network is working for the phone, so check airplane mode and Wi-Fi on the PC."),
        task("Project: help Ivan get to the garden", "<p>Ivan wants to come by bus, and Tess's PC is offline. Click, or tap, the symbols beside "
             "the clock to begin.</p>"
             + steps("Turn on Wi-Fi and join <strong>Green-Lane-Home</strong> with the practice password <strong>sunflower88</strong>.",
                     "Open the <strong>Browser</strong>. Search for <strong>bus times</strong> and open the bus 12 page.",
                     "Open <strong>Mail</strong>. Send Ivan a new email with a subject and a bus time."),
             NO_WIFI,
             JOIN + [("open", {"app": "browser"}), ("web_search", {"text": "bus times"}), go("bus-times.example"), ("open", {"app": "mail"}),
                     ("mail_send", {"to": "ivan@greenlane.example", "subject": "Bus times", "body": "The bus leaves Green Lane at 10:15."})],
             [check("is", "The PC is on Tess's Wi-Fi", "Switch Wi-Fi on and join Green-Lane-Home.", what="net.wifi", is_="Green-Lane-Home"),
              check("did", "You searched the web", "Search for bus times in the browser.", act="web_search"),
              check("is", "You found the bus times", "Open the result about bus 12.", what="web.seen", has="bus-times.example"),
              check("is", "Ivan has been sent an email", "Write to ivan@greenlane.example with a subject and a message.",
                    what="sent[to=ivan@greenlane.example].to", is_="ivan@greenlane.example")],
             ["Open the panel beside the clock.", "Turn on Wi-Fi and join Green-Lane-Home.", "Open the Browser.", "Search for bus times.",
              "Open the bus 12 result.", "Open Mail.", "Send Ivan an email with a time."],
             "Get online first, then find the time, then write.", project=True),
        learn("What you know now", "<p>You can get online, find things, judge them, email friends and fix common faults. Tess can now reach the world "
              "from her garden office.</p>"
              "<p>Want more? The <a href=\"../windows-course/index.html\">Windows 11 course</a> goes further with Wi-Fi settings and network faults.</p>",
              remember=["Check the name of a network before you join it.", "Think who wrote a page, and why.",
                        "Check an address before you send or open."]),
    ),
]

if __name__ == "__main__":
    write(6, L)
