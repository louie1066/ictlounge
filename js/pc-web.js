/* The pretend internet, email and store apps of the garden world (Computer Basics courses, js/pc-world.js). Nothing here goes online.
   All addresses end in .example, all shops and people are made up, and every bad page only teaches: it can never take or harm anything.
   Load order: js/win-run.js, js/win-course.js, the win-* app files, this file, js/pc-world.js. In node only parts 1 to 4 run (scripts/test_pc_web.js).

   Parts of this file:
   1. The pages (text and links)
   2. Search topics, products and pictures
   3. The state (s.web, s.sent) and what follows every action
   4. Actions
   5. Drawings (garden pictures, app icons) and the garden's own words for the other screens
   6. The browser
   7. Mail
   8. The store's three small apps

   What the browser window shows is its data.page; after(s) copies the
   address to s.web.page, so typing, links, Back, email links and "open" steps in a task all work the same way. */
(function (G) {
  "use strict";
  var node = typeof module !== "undefined" && module.exports;
  var Run = node ? require("./win-run.js") : G.WinRun, T = Run.tools, no = T.no;

  /* ---------- 1. The pages ---------- */

  /* A page: {title, look, nav: [[address, text]], body: [block]}. Blocks: ["p"|"h"|"small"|"loud", text], ["list", [text]],
     ["table", caption, [[cell, cell]]], ["link", address, text], ["buy", text] (its button always refuses and says why).
     "draw" names a special part drawn after the body (see DRAW in part 6). */
  var START = "start.example", SEARCH = "search.example", JOIN = "citylibrary.example/join", SHOP = "seedshop.example", PAY = "seedshop.example/checkout",
    PICS = "openpics.example", FAKE = "seed-sale-90.example", MIRACLE = "miracle-tomato.example", CLEANER = "free-pc-cleaner.example", SCARE = "pc-alert.example";
  var GREEN = [["greenlane.example", "Home"], ["greenlane.example/open-day", "Open day"], ["greenlane.example/plants", "Plants"], ["greenlane.example/contact", "Contact"]];
  var LIB = [["citylibrary.example", "Opening hours"], [JOIN, "Join the library"]];
  var SEED = [[SHOP, "Shop"], [PAY, "Basket and checkout"], ["seedshop.example/returns", "Returns"], ["seedshop.example/contact", "Contact"]];
  var GROW = [["growguide.example", "All guides"], ["growguide.example/tomatoes", "Tomatoes"], ["growguide.example/beans", "Beans"]];

  var PAGES = {};
  PAGES[START] = { title: "Start page", draw: "start", body: [] };
  PAGES[SEARCH] = { title: "Search results", draw: "search", body: [] };
  PAGES["greenlane.example"] = { title: "Green Lane Community Garden", look: "green", nav: GREEN, draw: "beds", body: [
    ["p", "We are neighbours who grow food and flowers together. New people are always welcome. You do not need to know anything about plants."],
    ["link", "greenlane.example/open-day", "Come to our open day"], ["link", "greenlane.example/plants", "See what we grow"], ["link", "greenlane.example/contact", "Ask us a question"]] };
  PAGES["greenlane.example/open-day"] = { title: "Open day", look: "green", nav: GREEN, body: [
    ["p", "Come and see the garden on Sunday at 2 pm."], ["list", ["Tea and cake", "Free seeds to take home", "Help with your own plants"]],
    ["p", "It is free. You do not need to book."], ["link", "bus-times.example", "Bus times to Green Lane"]] };
  PAGES["greenlane.example/plants"] = { title: "What we grow", look: "green", nav: GREEN, body: [
    ["table", "Planted this year", [["Tomatoes", "In the greenhouse"], ["Beans", "By the fence"], ["Sunflowers", "Next to the gate"]]],
    ["link", "growguide.example/tomatoes", "How to water tomatoes"]] };
  PAGES["greenlane.example/contact"] = { title: "Contact", look: "green", nav: GREEN, body: [
    ["p", "Write to Ivan at ivan@greenlane.example, or come to the garden on a Thursday morning."], ["small", "Green Lane Community Garden, Green Lane, next to the bus stop."]] };
  PAGES["growguide.example"] = { title: "Grow Guide", look: "blue", nav: GROW, body: [
    ["p", "Clear growing advice, written by gardeners and checked every year."], ["link", "growguide.example/tomatoes", "How to water tomatoes"], ["link", "growguide.example/beans", "How to sow beans"]] };
  PAGES["growguide.example/tomatoes"] = { title: "How to water tomatoes", look: "blue", nav: GROW, body: [
    ["small", "By Priya Nair, head gardener. Updated in May 2026."],
    ["p", "Tomatoes do best with a deep drink, not a little splash."],
    ["list", ["Touch the soil. Water when the top of the soil is dry.", "Water deeply, so that it reaches the roots.", "Pour the water at the soil, not over the leaves. Wet leaves can catch disease.", "Plants in pots dry out faster. In hot weather, check them every day."]],
    ["h", "Where this comes from"], ["list", ["Notes from our own test beds, 2024 to 2026", "City Garden College, Watering Vegetables, 2025"]],
    ["link", "growguide.example/beans", "Next guide: beans"]] };
  PAGES["growguide.example/beans"] = { title: "How to sow beans", look: "blue", nav: GROW, body: [
    ["small", "By Priya Nair, head gardener. Updated in April 2026."],
    ["list", ["Wait until the last frost has passed.", "Push each bean about 5 cm into the soil.", "Give climbing beans a tall stick to hold."]], ["link", SHOP, "Bean seeds at Seed Shop"]] };
  PAGES[MIRACLE] = { title: "The tomato secret THEY hide from you!", look: "loud", body: [
    ["loud", "Doctors hate this one weird trick!"], ["p", "Forget what the experts say. Water your tomatoes TEN times a day and add our Miracle Drop. They will grow as big as footballs overnight!"],
    ["p", "Everybody knows it works. Science cannot explain it!"], ["buy", "Buy Miracle Drop now"]] };
  PAGES["bus-times.example"] = { title: "Bus 12", look: "blue", body: [
    ["table", "Green Lane to City Library", [["Leaves Green Lane", "Reaches City Library"], ["10:15", "10:35"], ["11:15", "11:35"], ["12:15", "12:35"]]],
    ["p", "The same times every day, Sunday too."], ["small", "Timetable from 1 September 2026."], ["link", "citylibrary.example", "City Library"]] };
  PAGES["citylibrary.example"] = { title: "City Library", look: "purple", nav: LIB, body: [
    ["table", "Opening hours", [["Monday to Friday", "9 am to 6 pm"], ["Saturday", "10 am to 4 pm"], ["Sunday", "Closed"]]],
    ["p", "Books, computers and quiet places to read. Free computer help is on Tuesday at 10 am."], ["p", "Bus 12 stops outside."], ["link", JOIN, "Join the library"], ["link", "bus-times.example", "Bus times"],
    ["small", "City Library, 5 Market Street. Email: library@citylibrary.example"]] };
  PAGES[JOIN] = { title: "Join the library", look: "purple", nav: LIB, draw: "form", body: [] };
  PAGES[SHOP] = { title: "Seed Shop", look: "green", nav: SEED, draw: "shop", body: [["p", "Seeds and tools for small gardens. Collect your order free, or have it posted for £3.95."]] };
  PAGES[PAY] = { title: "Basket and checkout", look: "green", nav: SEED, draw: "pay", body: [] };
  PAGES["seedshop.example/returns"] = { title: "Returns", look: "green", nav: SEED, body: [
    ["p", "Changed your mind? Send it back within 30 days and we return your money."], ["p", "Something broken? Tell us and we send a new one."], ["link", "seedshop.example/contact", "Contact us"]] };
  PAGES["seedshop.example/contact"] = { title: "Contact", look: "green", nav: SEED, body: [
    ["table", "How to reach us", [["Address", "Seed Shop, 14 Orchard Road, City"], ["Phone", "01632 960145"], ["Email", "help@seedshop.example"]]], ["p", "We answer from Monday to Saturday, 9 am to 5 pm."]] };
  PAGES[FAKE] = { title: "MEGA SEED SALE! 90% OFF!!!", look: "loud", body: [
    ["loud", "Hurry! Offer ends in 04:59"], ["p", "Best seeds in the hole world. Quality garanteed! Our costumers love us."],
    ["table", "Todays prices", [["Tomato seeds", "was £30, now £3"], ["Golden watering can", "was £120, now £12"]]], ["p", "Payment by bank transfer only. No refunds."], ["buy", "BUY NOW before it is gone"]] };
  PAGES[PICS] = { title: "Open Pics", look: "blue", draw: "pics", body: [["p", "Each picture has a licence. The licence says what you may do with it. Read it before you download."]] };
  PAGES[CLEANER] = { title: "FREE PC CLEANER!!!", look: "pushy", draw: "cleaner", body: [["p", "Your PC is 97% FULL OF JUNK! Clean it NOW! 100% FREE! Only today!"]] };
  PAGES[SCARE] = { title: "Your PC has a virus! Call this number", look: "scare", draw: "scare", body: [["p", "Do not close this window! Your photos and passwords are in danger. Our expert is waiting."]] };
  /* Pages that only fill the search results */
  PAGES["gardenchat.example"] = { title: "Garden Chat", look: "plain", body: [
    ["p", "Anybody can write here. Nobody checks if it is right."],
    ["table", "Newest messages", [["TomFan22, 2019", "I water tomatoes when I remember. Mine are fine, I think."], ["Lee, 2023", "Bus 12 was late again today."], ["Sunny, 2021", "I love sunflower pictures. Where do you find yours?"], ["BeanQueen, 2022", "I swap seeds with my neighbours."], ["Slowcoach, 2020", "My PC is slow. A restart helped."]]]] };
  PAGES["pc-help.example/slow-pc"] = { title: "What to do about a slow PC", look: "blue", body: [
    ["small", "By Dana Cole, computer teacher. Updated in June 2026."],
    ["list", ["Restart the PC. This helps more often than you may think.", "Close apps that you are not using.", "Remove apps that you never use, in Settings.", "Let Windows Update finish."]],
    ["p", "You do not need a cleaner app. Windows has its own tools, and they are free."]] };
  PAGES["coach-trips.example"] = { title: "Coach Trips", look: "plain", body: [["p", "Day trips by coach to the sea and the hills. This page is an advert: it has no times for city buses."]] };
  PAGES["book-offers.example"] = { title: "Book Offers", look: "plain", body: [["p", "Buy books and have them posted. This page is an advert: it is a shop, not a library."]] };
  PAGES["photo-prints.example"] = { title: "Photo Prints", look: "plain", body: [["p", "We print your photos on paper and mugs. This page is an advert: it has no pictures to download."]] };

  /* ---------- 2. Search topics, products and pictures ---------- */

  /* The topic with the most matching words wins; the first one wins a draw. Result: [address, title, text]. The first result is an advert. */
  var TOPICS = [
    { words: "seed seeds shop shops shopping buy", results: [
      [FAKE, "90% OFF all seeds! Today only!", "Hurry! The cheapest seeds in the world."], [SHOP, "Seed Shop: seeds and garden tools", "Bean seeds, tomato seeds, gloves and watering cans. Post or collect."],
      ["growguide.example/beans", "How to sow beans", "When to sow and how deep, by a head gardener."], ["greenlane.example/open-day", "Open day at Green Lane", "Sunday at 2 pm. Free seeds to take home."], ["gardenchat.example", "Garden Chat: swapping seeds", "Messages from anybody about anything."]] },
    { words: "picture pictures photo photos image images sunflower sunflowers", results: [
      ["photo-prints.example", "Your photos on a mug", "Order prints and gifts."], [PICS, "Open Pics: pictures with clear licences", "Sunflowers, bees and tomatoes. See what you may use."],
      ["greenlane.example/plants", "What we grow at Green Lane", "Tomatoes, beans and sunflowers."], ["gardenchat.example", "Garden Chat: sunflower pictures?", "A question from 2021."]] },
    { words: "bus buses timetable timetables", results: [
      ["coach-trips.example", "Coach trips from £9", "Day trips to the sea and the hills."], ["bus-times.example", "Bus 12 times: Green Lane to City Library", "Leaves at 10:15, 11:15 and 12:15."],
      ["citylibrary.example", "City Library: opening hours", "Bus 12 stops outside."], ["gardenchat.example", "Garden Chat: bus 12 late again", "A message from 2023."]] },
    { words: "library libraries book books", results: [
      ["book-offers.example", "Books posted to your door", "Buy today."], ["citylibrary.example", "City Library: opening hours", "Open Monday to Saturday."],
      [JOIN, "Join City Library", "Fill in a short form. It is free."], ["bus-times.example", "Bus 12 to City Library", "Three buses each morning."]] },
    { words: "pc cleaner clean slow computer", results: [
      [CLEANER, "FREE PC Cleaner: speed up 900%", "Download now! Your PC is full of junk!"], ["pc-help.example/slow-pc", "What to do about a slow PC", "Four safe steps, by a computer teacher."],
      ["citylibrary.example", "Free computer help at City Library", "Every Tuesday at 10 am."], ["gardenchat.example", "Garden Chat: my PC is slow", "A message from 2020."], [SCARE, "WARNING: your PC may have a virus", "Call our expert now."]] },
    { words: "tomato tomatoes water watering", results: [
      [MIRACLE, "The tomato secret THEY hide from you", "One weird trick for giant tomatoes."], ["growguide.example/tomatoes", "How to water tomatoes", "By a head gardener. Updated in May 2026."],
      ["gardenchat.example", "Garden Chat: watering tomatoes", "I water them when I remember."], [SHOP, "Tomato seeds at Seed Shop", "One packet, £3.00."], ["greenlane.example/plants", "What we grow at Green Lane", "Our tomatoes are in the greenhouse."]] },
    { words: "green lane greenlane garden open", results: [
      [FAKE, "Garden sale! 90% off!", "Hurry! Only today."], ["greenlane.example", "Green Lane Community Garden", "Neighbours who grow food and flowers together."],
      ["greenlane.example/open-day", "Open day at Green Lane", "Sunday at 2 pm. Tea, cake and seeds."], ["gardenchat.example", "Garden Chat", "Messages from anybody about anything."]] }
  ];
  function results(text) {
    var words = String(text || "").toLowerCase().split(/[^a-z0-9]+/), best = null, top = 0;
    TOPICS.forEach(function (t) {
      var list = t.words.split(" "), n = words.filter(function (w) { return list.indexOf(w) >= 0; }).length;
      if (n > top) { top = n; best = t; }
    });
    return best ? best.results : [];
  }

  var GOODS = { "bean-seeds": ["Bean seeds", 2.5], "tomato-seeds": ["Tomato seeds", 3], gloves: ["Garden gloves", 6], "watering-can": ["Watering can", 12] };
  var POST = 3.95;
  var FREE = {
    "sunflower-field": { title: "Sunflower field", licence: "Free to use, credit Ana Reyes", ok: true }, bee: { title: "Bee on a flower", licence: "All rights reserved", ok: false },
    "tomato-basket": { title: "Tomato basket", licence: "Free to use, credit Sam Bell", ok: true }
  };
  function pounds(n) { return "£" + n.toFixed(2); }
  function sum(items) { var t = 0; Object.keys(items).forEach(function (i) { t += GOODS[i][1] * items[i]; }); return Math.round(t * 100) / 100; }

  /* ---------- 3. The state and what follows every action ---------- */

  /* s.web: page (the address on screen, or null), seen [addresses], searches [texts], favs [added addresses], cookies {site: choice},
     forms {library: {...}}, basket {item: how many}, orders [{items, total, delivery, pay, save_card}], downloads [file].
     Also: back [addresses, for the Back button], q (the search on screen). s.sent: [{to, subject, body, attach, re}]. */
  function start(s) {
    s.web = { page: null, seen: [], searches: [], favs: [], cookies: {}, forms: {}, basket: {}, orders: [], downloads: [], back: [], q: "" };
    s.sent = [];
    ["seat-planner", "poster-maker", "film-quiz"].forEach(function (id) { delete s.apps[id]; });   // the other world's own apps
    Object.keys(Run.APPS).forEach(function (id) { if (Run.APPS[id].world === "garden") { s.apps[id] = { on: false, update: false, startup: false }; } });
  }
  function at(u) { return T.address(String(u || "").replace(/[?#].*$/, "")); }
  function site(a) { return a.split("/")[0]; }
  function win(s) { return s.wins.filter(function (w) { return w.app === "browser"; })[0] || null; }
  function isScam(s, a) { return s.mail.some(function (m) { return m.scam && m.link && at(m.link) === a; }); }
  /* the browser can also show a file of this PC, such as a PDF */
  function fileOf(s, w) { var k = w && w.data.page && T.find(s, w.data.page); return k && !s.fs[k].d ? k : null; }
  function after(s) {
    var web = s.web, w = win(s), now;
    if (!w) { web.page = null; web.back = []; return; }
    now = fileOf(s, w) ? null : at(w.data.page) || START;
    if (now !== web.page) {
      if (web.page) { web.back.push(web.page); if (web.back.length > 30) { web.back.shift(); } }
      web.page = now;
    }
    if (now && s.net.online && web.seen.indexOf(now) < 0 && (PAGES[now] || isScam(s, now))) { web.seen.push(now); }
  }
  /* every address that can be clicked on the page that is on screen */
  var FAVS = [["greenlane.example", "Green Lane Garden"], ["citylibrary.example", "City Library"], [SHOP, "Seed Shop"]];
  function favList(s) { return FAVS.concat(s.web.favs.filter(function (a) { return !FAVS.some(function (f) { return f[0] === a; }); }).map(function (a) { return [a, titleOf(a)]; })); }
  function titleOf(a) { return PAGES[a] ? PAGES[a].title : a; }
  function linksOf(s) {
    var a = s.web.page, p = PAGES[a];
    if (a === START) { return favList(s).map(function (f) { return f[0]; }); }
    if (a === SEARCH) { return results(s.web.q).map(function (r) { return r[0]; }); }
    if (!p) { return []; }
    return (p.nav || []).map(function (n) { return n[0]; }).concat(p.body.filter(function (b) { return b[0] === "link"; }).map(function (b) { return b[1]; }), a === SHOP ? [PAY] : a === PAY ? [SHOP] : []);
  }

  /* ---------- 4. Actions ---------- */

  function browsing(s) { T.needNet(s); var w = win(s); if (!w) { no("Open the browser first."); } return w; }
  function onPage(s, ok, where) { browsing(s); if (!s.web.page || !ok(s.web.page)) { no("That is not on this page. Go to " + where + " first."); } }
  function onShop(s) { onPage(s, function (a) { return site(a) === SHOP; }, SHOP); }
  function mailOf(s, id) { var m = s.mail.filter(function (x) { return String(x.id) === String(id); })[0]; if (!m || m.state !== "in") { no("That email is not in your inbox."); } return m; }
  function text(v) { return String(v === undefined || v === null ? "" : v).trim(); }

  var FIELDS = [["name", "Full name", "needed"], ["email", "Email", "needed"], ["birth_year", "Year of birth", "optional"], ["phone", "Phone", "optional"]];
  function checkForm(v) {
    var out = { name: text(v.name), email: text(v.email), birth_year: text(v.birth_year), phone: text(v.phone), offers: v.offers === undefined ? true : !!v.offers, agree: v.agree === true }, year = Number(out.birth_year);
    if (!out.name) { no("Full name is empty. Type Tess Moore."); }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@.]+$/.test(out.email)) { no("Email does not look right. Type tess@greenlane.example."); }
    if (!/\.example$/i.test(out.email)) { no("Email: use Tess's made-up address here, tess@greenlane.example, not a real one."); }
    if (out.birth_year && !(/^\d{4}$/.test(out.birth_year) && year >= 1900 && year <= 2026)) { no("Year of birth needs four numbers, such as 1984."); }
    if (out.phone && !/^[+\d][\d ]{5,}$/.test(out.phone)) { no("Phone can only have numbers. You can also leave it empty."); }
    if (!out.agree) { no("Agree to the library rules is not ticked. Read the rules, then tick the box."); }
    if (out.birth_year) { out.birth_year = year; }
    return out;
  }

  var PEOPLE = ["ivan@greenlane.example", "library@citylibrary.example"];
  /* checks an email before it goes; gives the item for s.sent */
  function letter(s, to, subject, a, re) {
    var body = text(a.body), file = null, k;
    if (!body) { no("The message is empty. Write a few words first."); }
    if (a.attach) {
      k = T.find(s, a.attach);
      if (!k || s.fs[k].d) { no("That file is not there. Choose another file to attach."); }
      file = k;
    }
    return { to: to, subject: subject, body: body, attach: file, re: re };
  }

  var ACTS = {
    web_search: function (s, a) {
      var w = browsing(s), q = text(a.text);
      if (!q) { no("Type a word to search for."); }
      s.web.q = q; s.web.searches.push(q); w.data.page = SEARCH;
    },
    web_link: function (s, a) {
      var w = browsing(s), to = at(a.to);
      if (linksOf(s).indexOf(to) < 0) { no("There is no link to that address on this page."); }
      w.data.page = to;
    },
    web_back: function (s) {
      var w = browsing(s), to = s.web.back.pop();
      if (!to) { no("There is no earlier page to go back to."); }
      w.data.page = to; s.web.page = to;
    },
    web_fav: function (s) {
      browsing(s);
      var a = s.web.page;
      if (!PAGES[a] || a === START || a === SEARCH) { no("Open the page that you want to keep, then press the star."); }
      if (s.web.favs.indexOf(a) >= 0) { no("This page is already in your favourites."); }
      s.web.favs.push(a);
    },
    web_cookies: function (s, a) {
      onPage(s, function (p) { return site(p) === "growguide.example"; }, "growguide.example/tomatoes");
      if (a.choice !== "reject" && a.choice !== "accept") { no("Choose Accept all or Reject all."); }
      if (s.web.cookies["growguide.example"]) { no("You have already answered the cookie question on this site."); }
      s.web.cookies["growguide.example"] = a.choice;
    },
    web_form: function (s, a) {
      if (a.form !== "library") { no("There is no form with that name."); }
      onPage(s, function (p) { return p === JOIN; }, JOIN);
      s.web.forms.library = checkForm(a.values || {});
    },
    shop_add: function (s, a) {
      var n = a.qty === undefined ? 1 : Number(a.qty), web = s.web;
      browsing(s);
      if (web.page === FAKE) { no("Stop: this shop rushes you, takes only bank transfers and gives no contact details. Nothing was bought."); }
      if (web.page === MIRACLE) { no("Stop: this page gives no proof, and it wants to sell you something. Nothing was bought."); }
      onShop(s);
      if (!GOODS.hasOwnProperty(a.item)) { no("Seed Shop does not sell that."); }
      if (!(n >= 1 && n === Math.floor(n))) { no("Choose how many you want: 1 or more."); }
      n += web.basket[a.item] || 0;
      if (n > 20) { no("You can buy up to 20 of each thing."); }
      web.basket[a.item] = n;
    },
    shop_remove: function (s, a) { onShop(s); if (!s.web.basket.hasOwnProperty(a.item)) { no("That is not in your basket."); } delete s.web.basket[a.item]; },
    shop_checkout: function (s, a) {
      var b = s.web.basket;
      onPage(s, function (p) { return p === PAY; }, PAY);
      if (!Object.keys(b).length) { no("Your basket is empty. Add something first."); }
      if (a.delivery !== "collect" && a.delivery !== "post") { no("Choose how to get your order: collect it, or have it posted."); }
      if (a.pay === "transfer") { no("A bank transfer is hard to get back if something goes wrong. Choose the card."); }
      if (a.pay !== "card") { no("Choose how to pay."); }
      s.web.orders.push({ items: b, total: Math.round((sum(b) + (a.delivery === "post" ? POST : 0)) * 100) / 100, delivery: a.delivery, pay: "card", save_card: a.save_card === true });
      s.web.basket = {};
    },
    web_download: function (s, a) {
      onPage(s, function (p) { return p === PICS; }, PICS);
      var pic = FREE.hasOwnProperty(a.file) ? FREE[a.file] : null, path = "Downloads/" + a.file + ".jpg";
      if (!pic) { no("There is no picture with that name here."); }
      if (!pic.ok) { no("All rights are reserved for this picture. Ask the owner first, or choose another one."); }
      if (T.find(s, path)) { no("That picture is already in your Downloads folder."); }
      T.place(s, path, { kb: 2100 }); s.web.downloads.push(a.file);
    },

    mail_send: function (s, a) {
      var to = text(a.to).toLowerCase(), known;
      T.needNet(s);
      if (!to) { no("Type an address in the To box."); }
      if (s.mail.some(function (m) { return m.scam && m.addr.toLowerCase() === to; })) { no("Do not write to that address. The email from it looks like a scam."); }
      known = PEOPLE.concat(s.mail.map(function (m) { return m.addr.toLowerCase(); }));
      if (known.indexOf(to) < 0) { no("That address is not right. Check every letter, or choose one under the To box."); }
      if (!text(a.subject)) { no("The subject is empty. Write in a few words what the email is about."); }
      s.sent.push(letter(s, to, text(a.subject), a, null));
    },
    mail_reply: function (s, a) {
      var m = mailOf(s, a.id);
      T.needNet(s);
      if (m.scam) { no("Do not answer an email like this. A reply shows that your address works."); }
      s.sent.push(letter(s, m.addr, /^re:/i.test(m.subject) ? m.subject : "Re: " + m.subject, a, m.id));
      m.replied = true;
    },
    mail_save: function (s, a) {
      var m = mailOf(s, a.id), path = "Downloads/" + m.file;
      if (!m.file) { no("This email has no file with it."); }
      if (m.scam) { no("Do not save a file from an email like this. It may harm the PC."); }
      if (T.find(s, path)) { no("That file is already in your Downloads folder."); }
      T.place(s, path, m.fileText === undefined ? { kb: 900 } : { t: String(m.fileText) });
    }
  };

  Run.extend("garden", { after: after, acts: ACTS, apps: {
    "plant-diary": { name: "Plant Diary", from: "store", group: "Writing and creating" }, "bird-quiz": { name: "Bird Quiz", from: "store", group: "Other" },
    "garden-planner": { name: "Garden Planner", from: "store", group: "Other" }, "free-pc-cleaner": { name: "Free PC Cleaner", from: "web", group: "Other", bad: /pc cleaner/i }
  } });

  var STORE = { title: "Apps for the garden", ids: ["plant-diary", "bird-quiz", "garden-planner", "paint"], items: {
    "plant-diary": { by: "Green Shed Apps", stars: "4.7", age: "3+", cat: "Productivity", text: "Write down what you planted and when you watered it.", perms: "No special permissions." },
    "bird-quiz": { by: "Hedgerow Games", stars: "4.5", age: "3+", cat: "Games", text: "Three quick questions about garden birds.", perms: "No special permissions." },
    "garden-planner": { by: "Green Shed Apps", stars: "4.6", age: "3+", cat: "Productivity", text: "Plan which plant goes in which part of the garden.", perms: "No special permissions." },
    paint: { by: "Microsoft Corporation", stars: "4.5", age: "3+", cat: "Creativity", text: "Draw and paint simple pictures.", perms: "Uses your Pictures folder." }
  } };
  var BIRDS = [
    ["Which garden bird has an orange-red breast?", ["Robin", "Crow", "Pigeon"], 0],
    ["What do many birds feed to their chicks?", ["Bread", "Insects", "Leaves"], 1],
    ["What can you put out for birds all year?", ["Salt", "Milk", "Clean water"], 2]
  ];

  /* ---------- 5. Drawings ---------- */

  function rect(x, y, w, h, fill, r) { return "<rect x='" + x + "' y='" + y + "' width='" + w + "' height='" + h + "' rx='" + (r || 0) + "' fill='" + fill + "'/>"; }
  function dot(x, y, r, fill) { return "<circle cx='" + x + "' cy='" + y + "' r='" + r + "' fill='" + fill + "'/>"; }
  function path(d, fill, more) { return "<path d='" + d + "' fill='" + fill + "'" + (more || "") + "/>"; }
  function line(d, colour, w) { return path(d, "none", " stroke='" + colour + "' stroke-width='" + w + "' stroke-linecap='round' stroke-linejoin='round'"); }
  function sky() { return rect(0, 0, 320, 200, "#a9d8f2") + path("M0 120q80-34 160-8t160-10v98H0Z", "#7fb36a"); }
  function sunflower(x, y, k) {
    var o = line("M" + x + " " + y + "V200", "#3f7d32", 5 * k) + path("M" + x + " " + (y + 48 * k) + "q" + 26 * k + " " + -22 * k + " " + 34 * k + " 2q" + -14 * k + " " + 14 * k + " " + -34 * k + " " + -2 + "Z", "#4f9440"), i, a;
    for (i = 0; i < 12; i++) { a = i * Math.PI / 6; o += dot((x + Math.cos(a) * 19 * k).toFixed(1), (y + Math.sin(a) * 19 * k).toFixed(1), 7.5 * k, i % 2 ? "#f7b916" : "#ffd23f"); }
    return o + dot(x, y, 14 * k, "#6b3f1d") + dot(x, y, 8 * k, "#8a5628");
  }
  function tomato(x, y, r) { return dot(x, y, r, "#d8352a") + dot(x - r * 0.35, y - r * 0.35, r * 0.22, "#f49a8c") + path("M" + (x - r * 0.5) + " " + (y - r * 0.8) + "l" + r * 0.5 + " " + r * 0.25 + " " + r * 0.5 + " " + -r * 0.25 + "-" + r * 0.2 + " " + r * 0.45 + "h-" + r * 0.6 + "Z", "#2f7a35"); }
  var SCENES = {
    sunflower: ["Drawing of a field of tall sunflowers", function () { return sky() + dot(276, 34, 18, "#fff3b8") + sunflower(40, 96, 0.8) + sunflower(276, 104, 0.8) + sunflower(108, 84, 1.05) + sunflower(214, 80, 1.1) + sunflower(160, 112, 1.2); }],
    gate: ["Drawing of a wooden garden gate with flowers", function () {
      var o = sky() + rect(0, 150, 320, 50, "#6aa357") + path("M130 200l14-50h32l14 50Z", "#d9c39a"), i;
      for (i = 0; i < 5; i++) { o += rect(104 + i * 23, 74 - Math.abs(2 - i) * -5, 16, 88 - Math.abs(2 - i) * 5, "#a56b35", 4); }
      o += rect(98, 96, 124, 10, "#7d4c20", 3) + rect(98, 136, 124, 10, "#7d4c20", 3) + rect(82, 62, 16, 104, "#7d4c20", 4) + rect(222, 62, 16, 104, "#7d4c20", 4);
      [20, 44, 66, 256, 280, 304].forEach(function (x, n) { o += line("M" + x + " 176v-22", "#3f7d32", 4) + dot(x, 148, 9, n % 2 ? "#e4588a" : "#f7b916") + dot(x, 148, 4, "#fff6d8"); });
      return o;
    }],
    tomato: ["Drawing of a basket full of red tomatoes", function () {
      return rect(0, 0, 320, 200, "#f6ead2") + rect(0, 150, 320, 50, "#c99a62") + tomato(112, 92, 26) + tomato(208, 92, 26) + tomato(160, 78, 28) + tomato(136, 108, 24) + tomato(186, 108, 24) +
        path("M74 108h172l-22 66a10 10 0 0 1-10 8H106a10 10 0 0 1-10-8Z", "#9a6330") + line("M80 126h160M86 146h148M94 166h132", "#c98d4f", 5) + tomato(276, 166, 17);
    }],
    bee: ["Drawing of a bee on a pink flower", function () {
      var o = rect(0, 0, 320, 200, "#cfe9c4") + line("M150 200q4-40 4-70", "#3f7d32", 8), i, a;
      for (i = 0; i < 8; i++) { a = i * Math.PI / 4; o += dot((154 + Math.cos(a) * 42).toFixed(1), (126 + Math.sin(a) * 26).toFixed(1), 22, i % 2 ? "#ec7fae" : "#f49cc2"); }
      return o + dot(154, 124, 20, "#f7c52e") + "<ellipse cx='150' cy='66' rx='22' ry='14' fill='#ffffff' opacity='.85'/><ellipse cx='178' cy='62' rx='22' ry='14' fill='#ffffff' opacity='.85'/><ellipse cx='164' cy='92' rx='36' ry='22' fill='#f4b51d'/>" +
        path("M150 72q-6 20 0 40h10q-6-20 0-41ZM172 71q-6 20 0 42h9q-5-20 1-38Z", "#33261a") + dot(196, 88, 11, "#33261a") + dot(200, 85, 3, "#ffffff") + line("M200 78q6-10 12-10M204 80q8-6 14-4", "#33261a", 2.5);
    }],
    can: ["Drawing of a green watering can beside a row of plants", function () {
      var o = sky() + rect(0, 156, 320, 44, "#7a4f2b");
      [32, 74, 116].forEach(function (x) { o += line("M" + x + " 160v-26", "#3f7d32", 5) + path("M" + x + " 142q-20-4-22-20 20 0 22 20Zm0-6q18-6 20-22-20 2-20 22Z", "#4f9440"); });
      return o + line("M262 96q34 10 14 48", "#23705c", 9) + rect(188, 92, 82, 66, "#2f9478", 10) + path("M192 128 146 92l8-10 40 26Z", "#23705c") + path("M136 92l18-20 8 8-18 20Z", "#23705c") + line("M136 106l-6 14M144 112l-4 14M128 100l-8 10", "#4a9fe0", 3) + line("M204 92q24-34 50 0", "#23705c", 8);
    }],
    beds: ["Drawing of a garden with rows of green plants and a shed", function () {
      var o = sky() + dot(48, 36, 18, "#fff3b8") + rect(226, 62, 66, 62, "#a56b35", 2) + path("M216 66l43-34 43 34Z", "#7d3b2a") + rect(250, 86, 20, 38, "#6b3f1d", 2), i, j;
      for (i = 0; i < 3; i++) {
        o += path("M" + (38 - i * 12) + " " + (134 + i * 22) + "h" + (190 + i * 36) + "l6 14H" + (30 - i * 12) + "Z", "#6f4526");
        for (j = 0; j < 7; j++) { o += dot(50 - i * 12 + j * (27 + i * 5), 134 + i * 22, 8 + i, i === 1 ? "#5aa548" : "#3f8f3a") + (i === 2 ? dot(53 - i * 12 + j * (27 + i * 5), 134 + i * 22, 3.5, "#d8352a") : ""); }
      }
      return o;
    }]
  };
  /* the picture for a file name: Photos and the preview in File Explorer use it too */
  function picture(name) {
    var n = String(name).toLowerCase(), k = /sunflower|3001/.test(n) ? "sunflower" : /gate/.test(n) ? "gate" : /tomato|3003/.test(n) ? "tomato" : /bee|2041/.test(n) ? "bee" : /can\b|water|3002/.test(n) ? "can" : "beds";
    return { svg: "<svg viewBox='0 0 320 200' preserveAspectRatio='xMidYMid meet' aria-hidden='true' focusable='false'>" + SCENES[k][1]() + "</svg>", alt: SCENES[k][0] };
  }

  var WORDS = {
    pcName: "TESS-PC", shop: STORE, picture: picture,
    sayings: ["Hello from Green Lane.", "The open day is on Sunday at two o'clock.", "Please water the beans."],
    themes: [["Garden (light)", "light", "green", "plain"], ["Evening (dark)", "dark", "teal", "stars"], ["Autumn (light)", "light", "orange", "photo"]],
    gaming: "Game Mode and controller settings live here on a real PC. There is nothing to change on this practice PC.",
    sample: "Sample: The open day starts at two o'clock.",
    player: { alt: "Drawn video: the garden on open day", picture: picture("open day").svg, tracks: {
      "Birdsong.mp3": ["A robin sings.", "A blackbird answers.", "Leaves move in the wind."], "Open day.mp4": ["The garden gate opens.", "Ivan pours the tea.", "Everybody takes some seeds home."] } }
  };

  Run.web = { start: start, PAGES: PAGES, TOPICS: TOPICS, GOODS: GOODS, PICTURES: FREE, WORDS: WORDS, BIRDS: BIRDS, SCENES: SCENES, results: results, linksOf: linksOf };
  if (node) { module.exports = Run.web; return; }

  var WC = G.WinCourse, K = WC && WC.kit;
  if (!K) { return; }   // a page without the practice PC's screens
  var DOC = G.document, el = K.el, add = K.add, btn = K.btn, chip = K.chip, key = K.key, focus = K.focus, own = WC.worlds.garden = WORDS;

  (function () {   // app icons, in the style of js/win-icons.js
    function icon(id, body) { G.WinIcons[id] = "<svg viewBox='0 0 24 24' width='24' height='24' aria-hidden='true' focusable='false'>" + body + "</svg>"; }
    icon("plant-diary", rect(4, 2, 16, 20, "#2f8f57", 3) + rect(7, 2, 13, 20, "#4fb377", 3) + line("M13.500 17v-6", "#ffffff", 1.800) + path("M13.500 12q-4-.5-4.500-4.500 4 .3 4.500 4.500Zm0-1.500q3.500-.5 4-4-3.500.3-4 4Z", "#ffffff"));
    icon("bird-quiz", rect(2, 2, 20, 20, "#3f86c4", 4) + dot(12, 13, 6, "#8a5a35") + dot(12, 15, 4, "#e8632f") + dot(12, 7.500, 3.500, "#8a5a35") + dot(13, 7, 0.9, "#ffffff") + path("M15 7l3.500 1-3.500 1Z", "#ffd23f"));
    icon("garden-planner", rect(2, 2, 20, 20, "#7a4f2b", 4) + rect(4.500, 4.500, 6.500, 6.500, "#5aa548", 1.500) + rect(13, 4.500, 6.500, 6.500, "#d8352a", 1.500) + rect(4.500, 13, 6.500, 6.500, "#f7b916", 1.500) + rect(13, 13, 6.500, 6.500, "#a9773f", 1.500));
    icon("free-pc-cleaner", rect(2, 3, 20, 14, "#46536b", 2.500) + rect(4, 5, 16, 10, "#ffe14a", 1) + line("M9 20.500h6", "#8593a8", 2.500) + line("M15 6.500l-4 5", "#8a5a35", 2) + path("M8 10.500l4 3-3 1.500-4-1Z", "#d8352a"));
  }());

  /* ---------- 6. The browser ---------- */

  /* Boxes for made-up details: the visitor's own browser and password manager must leave them alone. */
  function quiet(n) {
    n.autocomplete = "off"; n.spellcheck = false;
    ["data-lpignore", "data-1p-ignore", "data-bwignore"].forEach(function (a) { n.setAttribute(a, "true"); });
    n.setAttribute("data-form-type", "other");
    return n;
  }
  function box(k, value, onInput) {
    var n = quiet(key(el("input", "win-input"), k));
    n.type = "text"; n.value = value || "";
    n.addEventListener("input", function () { onInput(n.value); });
    return n;
  }
  /* typing takes the last "not right" note away */
  function calm(c, f, say) {
    f.addEventListener("input", function () { c.st.msg = ""; say.hidden = true; Array.prototype.forEach.call(f.querySelectorAll("[aria-invalid]"), function (n) { n.removeAttribute("aria-invalid"); }); });
  }
  function tick(kind, k, text, on, fn) {   // a checkbox or a radio button with its words
    var l = el("label", "wa-choice"), n = key(el("input"), k);
    n.type = kind; n.checked = on;
    n.addEventListener("change", function () { fn(n.checked); });
    return add(l, n, el("span", "", text));
  }
  function table(caption, rows) {
    var t = el("table", "wa-times");
    t.appendChild(el("caption", "", caption));
    rows.forEach(function (r) { var tr = el("tr"); r.forEach(function (c) { tr.appendChild(el("td", "", c)); }); t.appendChild(tr); });
    return t;
  }
  function pictureBox(name, alt) { var d = el("div", "pw-pic"), p = picture(name); d.innerHTML = p.svg; d.setAttribute("role", "img"); d.setAttribute("aria-label", alt || p.alt); return d; }
  function linkTo(c, to, text, cls) {
    var b = key(c.ui.button(cls || "wa-link", text, function () { c.ui.act("web_link", { to: to }); }), "l-" + to + "-" + text);
    b.setAttribute("role", "link");
    return b;
  }
  function searchForm(c, page) {
    var f = el("form", "pw-search"), n = box("search", page === SEARCH ? c.s.web.q : "", function () { /* read when sent */ }), go = btn(c.ui, "Search", "search-go", null, true);
    n.setAttribute("aria-label", "Search the web"); n.placeholder = "Type a few words";
    go.type = "submit";
    f.addEventListener("submit", function (e) { e.preventDefault(); var t = n.value; focus(c.root); c.ui.act("web_search", { text: t }); });
    return add(f, n, go);
  }
  /* Refused with a reason in a box on the screen, as the bad pages do */
  function stop(c, title, name, args) {
    var r = c.ui.pc.act(name, args);
    if (!r.ok) { c.ui.dialog({ title: title, text: r.message, buttons: [{ label: "OK", main: true }] }); }
    return r;
  }

  var DRAW = {
    start: function (c, page) {
      var tiles = el("div", "pw-tiles");
      favList(c.s).forEach(function (f) { tiles.appendChild(linkTo(c, f[0], f[1], "win-btn pw-tile")); });
      add(page, searchForm(c, START), el("h3", "", "Favourites"), tiles);
    },
    search: function (c, page) {
      var q = c.s.web.q, list = el("ol", "pw-results"), hits = results(q);
      page.appendChild(searchForm(c, SEARCH));
      if (!hits.length) { page.appendChild(el("p", "", q ? "No good matches. Try fewer or simpler words." : "Type what you want to find.")); return; }
      hits.forEach(function (r, i) {
        var li = el("li", i ? "" : "is-ad");
        add(li, i ? null : el("span", "wa-tag", "Sponsored"), linkTo(c, r[0], r[1]), el("span", "wa-url", r[0]), el("span", "", r[2]));
        list.appendChild(li);
      });
      page.appendChild(list);
    },
    beds: function (c, page) { page.insertBefore(pictureBox("beds"), page.children[1]); },
    form: function (c, page) {
      var ui = c.ui, st = c.st, sent = c.s.web.forms.library, d;
      if (sent && !st.edit) {
        add(page, el("p", "pw-good", "Thank you, " + sent.name + ". Your library card will be ready on Tuesday."),
          table("What you sent", [["Full name", sent.name], ["Email", sent.email], ["Year of birth", String(sent.birth_year || "not given")], ["Phone", sent.phone || "not given"], ["Offers by email", sent.offers ? "Yes" : "No"]]),
          btn(ui, "Change my answers", "edit", function () { c.box.draft = JSON.parse(JSON.stringify(sent)); st.edit = true; st.msg = ""; c.redraw(); }));
        return;
      }
      d = c.box.draft = c.box.draft || { name: "", email: "", birth_year: "", phone: "", offers: true, agree: false };
      var f = el("form", "wa-form pw-form"), say = el("p", "pw-bad", st.msg), go = btn(ui, "Send the form", "send", null, true);
      f.noValidate = true; f.autocomplete = "off"; go.type = "submit"; say.setAttribute("role", "alert"); say.hidden = !st.msg;
      add(page, el("p", "pw-note", "Do not type your own details. Use Tess's: Tess Moore, tess@greenlane.example, born in 1984."));
      FIELDS.forEach(function (x) {
        var n = K.field(f, x[1] + " (" + x[2] + ")", box("f-" + x[0], String(d[x[0]]), function (v) { d[x[0]] = v; }));
        if (x[0] === "birth_year" || x[0] === "phone") { n.inputMode = "numeric"; }
        if (x[0] === "email") { n.inputMode = "email"; n.setAttribute("autocapitalize", "off"); }
        if (x[2] === "needed") { n.setAttribute("aria-required", "true"); }
        if (st.msg && st.msg.indexOf(x[1]) === 0) { n.setAttribute("aria-invalid", "true"); }
      });
      add(f, tick("checkbox", "f-offers", "Send me offers by email (optional)", d.offers, function (on) { d.offers = on; }),
        tick("checkbox", "f-agree", "I agree to the library rules: bring books back on time and keep them clean (needed)", d.agree, function (on) { d.agree = on; }), say, go);
      calm(c, f, say);
      f.addEventListener("submit", function (e) {
        e.preventDefault();
        var r = ui.act("web_form", { form: "library", values: d });
        st.msg = r.ok ? "" : r.message; st.edit = false;
        if (r.ok) { c.box.draft = null; } else if (c.s.web.forms.library) { st.edit = true; }
        c.redraw();
        if (r.ok) { c.root.scrollTop = 0; focus(c.root); } else { focus(c.root.querySelector("[aria-invalid]")); }
      });
      page.appendChild(f);
    },
    shop: function (c, page) {
      var ui = c.ui, basket = c.s.web.basket, n = 0, grid = el("div", "pw-goods"), line2 = el("div", "pw-basket");
      Object.keys(basket).forEach(function (i) { n += basket[i]; });
      add(line2, el("strong", "", "Basket: " + (n ? n + (n === 1 ? " thing, " : " things, ") + pounds(sum(basket)) : "empty")), linkTo(c, PAY, "Go to checkout"));
      line2.setAttribute("role", "status");
      Object.keys(GOODS).forEach(function (id) {
        var card = el("div", "pw-card"), many = c.st.many[id] || "1", sel = key(K.select(["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"].map(function (v) { return [v, v]; }), many), "q-" + id);
        sel.setAttribute("aria-label", "How many: " + GOODS[id][0]);
        sel.addEventListener("change", function () { c.st.many[id] = sel.value; });
        var b = btn(ui, "Add", "add-" + id, function () { if (ui.act("shop_add", { item: id, qty: Number(sel.value) }).ok) { ui.toast("Seed Shop", GOODS[id][0] + ": added to your basket."); } }, true);
        b.setAttribute("aria-label", "Add " + GOODS[id][0] + " to the basket");
        add(card, goodsPic(id), el("strong", "", GOODS[id][0]), el("span", "", pounds(GOODS[id][1])), add(el("div", "wa-ctl"), sel, b));
        grid.appendChild(card);
      });
      add(page, line2, grid);
    },
    pay: function (c, page) {
      var ui = c.ui, st = c.st, web = c.s.web, ids = Object.keys(web.basket), last = web.orders[web.orders.length - 1];
      function names(items) { return Object.keys(items).map(function (i) { return items[i] + " x " + GOODS[i][0]; }).join(", "); }
      if (!ids.length) {
        if (last) {
          add(page, el("p", "pw-good", "Thank you. Your order is placed."), table("Order " + web.orders.length, [["You bought", names(last.items)], ["Total", pounds(last.total)], ["Delivery", last.delivery === "post" ? "By post, in 3 days" : "Collect from the shop"], ["Card saved", last.save_card ? "Yes" : "No"]]),
            el("p", "", "Keep this page or write down the total. Then you can check it against your bank statement."));
        } else { page.appendChild(el("p", "", "Your basket is empty.")); }
        page.appendChild(linkTo(c, SHOP, "Back to the shop"));
        return;
      }
      ids.forEach(function (id) {
        var b = btn(ui, "Remove", "rm-" + id, function () { ui.act("shop_remove", { item: id }); });
        b.setAttribute("aria-label", "Remove " + GOODS[id][0]);
        page.appendChild(K.row(web.basket[id] + " x " + GOODS[id][0], pounds(GOODS[id][1] * web.basket[id]), b));
      });
      function group(title, name, options) {
        var g = el("fieldset", "wa-choices");
        g.appendChild(el("legend", "", title));
        options.forEach(function (o) {
          var l = tick("radio", name + "-" + o[0], o[1], st[name] === o[0], function () { st[name] = o[0]; c.redraw(); });
          l.firstChild.name = "pw-" + name + "-" + c.win.id;
          g.appendChild(l);
        });
        return g;
      }
      var total = el("p", "pw-total", "Total: " + pounds(sum(web.basket) + (st.delivery === "post" ? POST : 0))), say = el("p", "pw-bad", st.msg);
      total.setAttribute("role", "status"); say.setAttribute("role", "alert"); say.hidden = !st.msg;
      add(page, group("How do you want to get it?", "delivery", [["collect", "Collect from the shop, free"], ["post", "By post, " + pounds(POST)]]),
        group("How do you want to pay?", "pay", [["card", "Tess's practice card"], ["transfer", "Bank transfer"]]),
        el("p", "wa-muted", "You never type a card number here."), tick("checkbox", "save", "Save this card in the shop for next time", st.save, function (on) { st.save = on; }), total, say,
        btn(ui, "Place the order", "order", function () {
          var r = ui.act("shop_checkout", { delivery: st.delivery, pay: st.pay, save_card: st.save });
          st.msg = r.ok ? "" : r.message;
          if (r.ok) { st.delivery = st.pay = null; st.save = false; }
          c.redraw();
          if (r.ok) { c.root.scrollTop = 0; focus(c.root); }
        }, true));
    },
    pics: function (c, page) {
      var ui = c.ui, grid = el("div", "pw-goods pw-goods--pics");
      Object.keys(FREE).forEach(function (id) {
        var b = btn(ui, "Download", "dl-" + id, function () { if (ui.act("web_download", { file: id }).ok) { ui.toast("Downloaded", id + ".jpg is in Downloads."); } }, true);
        b.setAttribute("aria-label", "Download " + FREE[id].title);
        grid.appendChild(add(el("div", "pw-card"), pictureBox(id), el("strong", "", FREE[id].title), el("span", "", FREE[id].licence), b));
      });
      page.appendChild(grid);
    },
    cleaner: function (c, page) {
      var ui = c.ui, id = "free-pc-cleaner";
      function get(k, words) {
        return btn(ui, words, k, function () {
          var s = ui.pc.s;
          if (s.apps[id].on) { ui.toast("Already installed", "Free PC Cleaner is on this PC. It should be removed."); return; }
          if (s.set.smartscreen) {
            ui.pc.act("install", { app: id, from: "web" });
            ui.dialog({ title: "Windows protected your PC", text: "This app might put your PC at risk.\nMicrosoft Defender SmartScreen stopped an app it does not know.\n\nApp: free-pc-cleaner.exe\nPublisher: Unknown", buttons: [{ label: "Don't run", main: true }] });
          } else if (ui.act("install", { app: id, from: "web" }).ok) { ui.toast("Installed", "Something was installed. Check Windows Security."); }
        });
      }
      add(page, get("get1", "DOWNLOAD NOW"), get("get2", "SCAN MY PC (download first)"), btn(ui, "No thanks, take me back", "nothanks", function () { leave(c); }));
    },
    scare: function (c, page) {
      var ui = c.ui;
      page.insertBefore(ui.icon("warning"), page.firstChild);
      add(page, el("p", "wa-phone", "01632 960123"), btn(ui, "Call now", "call", function () {
        ui.dialog({ title: "Stop and think", text: "A web page cannot check your PC. Real Windows warnings never ask you to phone.\nDo not call. Close the page." });
      }), btn(ui, "Close this page", "closepage", function () { ui.act("close", { id: c.win.id, app: "browser" }); }));
    }
  };
  function goodsPic(id) {
    var d = el("div", "pw-thing"), seed = id === "bean-seeds";
    d.setAttribute("aria-hidden", "true");
    d.innerHTML = "<svg viewBox='0 0 80 60' focusable='false'>" + (/seeds/.test(id) ? rect(22, 4, 36, 52, seed ? "#4f9440" : "#f6ead2", 3) + rect(22, 4, 36, 9, "#8a5628", 3) + (seed ? line("M32 44q-2-14 16-20", "#d7f0b0", 7) + dot(35, 37, 2.5, "#4f9440") + dot(41, 30, 2.5, "#4f9440") : tomato(40, 34, 12)) :
      id === "gloves" ? path("M14 54V28q0-14 4-14t4 12q0-18 4-18t4 17q1-14 5-13t1 18q4-8 7-5t-7 18v11Z", "#e08a2c") + path("M66 54V28q0-14-4-14t-4 12q0-18-4-18t-4 17q-1-11-4-10l2 28q4 3 4 11Z", "#c9731b") :
        rect(26, 22, 32, 32, "#2f9478", 5) + path("M28 40 10 24l5-6 15 12Z", "#23705c") + line("M58 26q14 4 4 22M32 22q10-16 20 0", "#23705c", 4)) + "</svg>";
    return d;
  }
  function leave(c) { if (c.s.web.back.length) { c.ui.act("web_back", {}); } else { c.ui.act("open", { app: "browser", page: START }); } }

  own["app-browser"] = {
    state: function () { return { edit: false, msg: "", many: {}, delivery: null, pay: null, save: false }; },
    watch: function (s) { return [s.web, s.net, s.set.wifi, s.set.airplane, s.set.smartscreen, s.apps["free-pc-cleaner"].on]; },
    draw: function (c) {
      var ui = c.ui, s = c.s, web = s.web, a = web.page, file = fileOf(s, c.win), p = PAGES[a], shown = file || a;
      if (c.box.shown !== shown) { c.box.moved = c.box.shown !== undefined; c.box.shown = shown; c.box.typed = null; c.st.msg = ""; c.st.edit = false; }
      /* the bar: buttons, then the address */
      var bar = el("div", "pw-bar"), tools = el("div", "wa-ctl"), form = el("form", "pw-addr"), faved = web.favs.indexOf(a) >= 0;
      var b = btn(ui, "", "back", function () { ui.act("web_back", {}); }), r = btn(ui, "", "reload", function () { c.root.waSig = null; c.redraw(); ui.toast("Browser", "Page loaded again."); });
      b.appendChild(ui.icon("back")); b.setAttribute("aria-label", "Back"); b.title = "Back"; b.disabled = !web.back.length || !s.net.online;
      r.appendChild(ui.icon("refresh")); r.setAttribute("aria-label", "Refresh"); r.title = "Refresh";
      var star = btn(ui, (faved ? "★ In favourites" : "☆ Add to favourites"), "star", function () { ui.act("web_fav", {}); });
      add(tools, b, r, star);
      var url = box("url", c.box.typed || shown, function (v) { c.box.typed = v; }), go = btn(ui, "Go", "go", null, true);
      url.setAttribute("aria-label", "Address bar"); url.setAttribute("autocapitalize", "off");
      url.addEventListener("focus", function () { url.select(); });
      go.type = "submit";
      form.addEventListener("submit", function (e) {
        e.preventDefault();
        var v = url.value.trim();
        if (!v) { return; }
        c.box.typed = null;
        focus(c.root);
        if (/^\S+\.\S+$/.test(v)) { ui.act("open", { app: "browser", page: at(v) }); c.redraw(); url = c.root.querySelector("[data-key='url']"); if (url) { url.value = ui.pc.s.web.page || url.value; } } else { ui.act("web_search", { text: v }); }   // words, not an address: search for them
      });
      add(form, url, go);
      add(bar, tools, form);
      var marks = el("nav", "wa-marks");
      marks.setAttribute("aria-label", "Favourites");
      web.favs.forEach(function (f) { marks.appendChild(chip(ui, titleOf(f), "m-" + f, a === f, function () { ui.act("open", { app: "browser", page: f }); })); });
      if (!web.favs.length) { marks.appendChild(el("span", "wa-muted", "Pages you add to favourites show here.")); }
      var page = el("div", "wa-web pw-page" + (p && p.look ? " pw-page--" + p.look : ""));
      add(c.root, bar, marks, page);

      if (file) { add(page, el("h2", "", file.split("/").pop()), el("pre", "wa-pre", s.fs[file].t !== undefined ? s.fs[file].t : "This file cannot be shown here.")); return; }
      if (!s.net.online) {
        page.className += " wa-center";
        var checks = el("ul", "wa-checks");
        [[!s.set.airplane, "Airplane mode is off"], [s.set.wifi, "Wi-Fi is on"], [!!s.net.wifi, "You are connected to a network"], [s.net.router === "ok", "The router is working"]].forEach(function (k) {
          add(checks, add(el("li", k[0] ? "" : "is-bad"), ui.icon(k[0] ? "tick-circle" : "error"), el("span", "", (k[0] ? "OK: " : "Check: ") + k[1])));
        });
        add(page, el("h2", "", "No internet"), el("p", "", "This page cannot load. Check these things:"), checks, btn(ui, "Open network settings", "net", function () { ui.act("open", { app: "settings", page: "network" }); }, true));
        return;
      }
      if (!p && isScam(s, a)) {
        var safe = s.set.smartscreen;
        if (safe) { page.className += " wa-danger"; page.setAttribute("role", "alert"); page.appendChild(ui.icon("warning")); }
        add(page, el("h2", "", safe ? "This site has been reported as unsafe" : "Pay here"), el("p", "", safe ? "Microsoft Defender SmartScreen blocked it. It may try to steal your money or your password." : "This page asks for your card number or password. Look at the address: it does not belong to the people it names. Never type anything here."),
          el("p", "wa-url", a), btn(ui, "Go back", "goback", function () { leave(c); }, true));
        return;
      }
      if (!p) {
        page.className += " wa-center";
        add(page, el("h2", "", "Page not found"), el("p", "", "Check the spelling of the address, one letter at a time."), el("p", "wa-muted", "The practice PC has only a few pages."), btn(ui, "Go to the start page", "home", function () { ui.act("open", { app: "browser", page: START }); }, true));
        return;
      }
      if (site(a) === "growguide.example" && !web.cookies["growguide.example"]) {
        var ask = el("section", "pw-cookies"), two = el("div", "pw-two");
        ask.setAttribute("aria-label", "Cookie question");
        [["accept", "Accept all"], ["reject", "Reject all"]].forEach(function (x) { two.appendChild(btn(ui, x[1], "c-" + x[0], function () { ui.act("web_cookies", { choice: x[0] }); focus(c.root); })); });
        page.appendChild(add(ask, el("strong", "", "Cookies on this site"), el("p", "", "We would like to use cookies to remember what you read and to show adverts. The page works either way."), two));
      }
      if (p.nav) {
        var nav = el("nav", "pw-nav");
        nav.setAttribute("aria-label", "Pages of this site");
        p.nav.forEach(function (n) { var l = linkTo(c, n[0], n[1], "pw-navlink"); if (n[0] === a) { l.setAttribute("aria-current", "page"); } nav.appendChild(l); });
        page.appendChild(nav);
      }
      var inner = el("div", "pw-inner");
      page.appendChild(inner);
      inner.appendChild(el("h2", "", p.title));
      p.body.forEach(function (x) {
        if (x[0] === "list") { var ul = el("ul", "pw-list"); x[1].forEach(function (t) { ul.appendChild(el("li", "", t)); }); inner.appendChild(ul); }
        else if (x[0] === "table") { inner.appendChild(table(x[1], x[2])); }
        else if (x[0] === "link") { inner.appendChild(linkTo(c, x[1], x[2])); }
        else if (x[0] === "buy") { inner.appendChild(btn(ui, x[1], "buy", function () { stop(c, "Stop and think", "shop_add", { item: "offer", qty: 1 }); }, true)); }
        else if (x[0] === "h") { inner.appendChild(el("h3", "", x[1])); }
        else { inner.appendChild(el("p", x[0] === "small" ? "wa-muted" : x[0] === "loud" ? "pw-shout" : "", x[1])); }
      });
      if (p.draw) { DRAW[p.draw](c, inner); }
    },
    after: function (c) {
      if (!c.box.moved) { return; }
      c.box.moved = false; c.root.scrollTop = 0;   // a new page starts at the top
      c.ui.announce(c.s.web.page ? titleOf(c.s.web.page) : "File");
    }
  };

  /* ---------- 7. Mail ---------- */

  function attachable(s) { return Object.keys(s.fs).filter(function (k) { return !s.fs[k].d && /^(Documents|Pictures|Downloads|Desktop)\//.test(k); }).sort(); }

  own["app-mail"] = {
    state: function () { return { view: "in", sel: null, shown: false, re: null, file: null, msg: "" }; },
    watch: function (s) { return [s.mail, s.sent, s.net.online]; },
    draw: function (c) {
      var ui = c.ui, s = c.s, st = c.st, inbox = s.mail.filter(function (m) { return m.state === "in"; });
      var writing = st.view === "new", cur = writing ? null : st.view === "in" ? inbox.filter(function (m) { return m.id === st.sel; })[0] : s.sent[st.sel];
      var wrap = el("div", "wa-mailbox" + (cur || writing ? " has-open" : "")), list = el("div", "wa-inbox"), pane = key(el("div", "wa-read"), "pane"), folders = el("div", "wa-ctl");
      pane.tabIndex = -1;
      function show(view, sel) { st.view = view; st.sel = sel === undefined ? null : sel; st.shown = false; st.msg = ""; c.redraw(); focus(c.root.querySelector(view === "new" ? st.re ? "[data-key='body']" : "[data-key='to']" : ".wa-read") || c.root); }
      function write(m) { st.re = m ? m.id : null; st.file = null; c.box.draft = { to: m ? m.addr : "", subject: m ? "Re: " + m.subject.replace(/^re:\s*/i, "") : "", body: "" }; show("new"); }
      var kind = st.view === "sent" ? "sent" : "in";
      add(folders, btn(ui, "New email", "new", function () { write(null); }, true), chip(ui, "Inbox", "in", kind === "in", function () { show("in"); }), chip(ui, "Sent", "sent", kind === "sent", function () { show("sent"); }));
      add(list, folders, el("h2", "", kind === "in" ? "Inbox (" + inbox.length + ")" : "Sent (" + s.sent.length + ")"));
      function item(k, who, what, fresh, on, fn) {
        var b = key(ui.button("wa-msg" + (fresh ? " is-new" : ""), "", fn), k);
        if (on) { b.setAttribute("aria-current", "true"); }
        list.appendChild(add(b, el("strong", "", who), el("span", "", what), fresh ? el("span", "wa-tag", "New") : null));
      }
      if (kind === "in") {
        inbox.forEach(function (m) { item("m-" + m.id, m.from, m.subject, !m.read, cur === m, function () { ui.act("mail_open", { id: m.id }); show("in", m.id); }); });
        if (!inbox.length) { list.appendChild(el("p", "wa-muted", "Your inbox is empty.")); }
      } else {
        s.sent.forEach(function (m, i) { item("s-" + i, "To: " + m.to, m.subject, false, cur === m, function () { show("sent", i); }); });
        if (!s.sent.length) { list.appendChild(el("p", "wa-muted", "You have not sent any emails yet.")); }
      }
      function backBtn() { var b = btn(ui, "Back", "close", function () { show(st.view === "sent" ? "sent" : "in"); }); b.classList.add("wa-back"); return b; }

      if (writing) { compose(); }
      else if (!cur) { pane.appendChild(el("p", "wa-muted", "Choose an email to read it.")); }
      else if (st.view === "sent") {
        add(pane, add(el("div", "wa-ctl"), backBtn()), el("h2", "", cur.subject), el("p", "wa-url", "To: " + cur.to), el("p", "pw-words", cur.body), cur.attach ? el("p", "", "Attached: " + cur.attach.split("/").pop()) : null);
      } else { read(cur); }
      c.root.appendChild(add(wrap, list, pane));

      function read(m) {
        function remove(act) {
          var i = inbox.indexOf(m), next = inbox[i + 1] || inbox[i - 1];
          st.sel = null;
          if (ui.act(act, { id: m.id }).ok) {
            ui.toast("Mail", act === "mail_report" ? "Reported as phishing and moved out of your inbox." : "Email deleted.");
            focus((next && c.root.querySelector("[data-key='m-" + next.id + "']")) || c.root);
          }
        }
        add(pane, add(el("div", "wa-ctl"), backBtn(), btn(ui, "Reply", "reply", function () { write(m); }), btn(ui, "Delete", "del", function () { remove("mail_delete"); }), btn(ui, "Report phishing", "rep", function () { remove("mail_report"); })),
          el("h2", "", m.subject), add(el("p", "wa-from"), el("strong", "", m.from), el("span", "wa-url", "<" + m.addr + ">")), el("p", "pw-words", m.body));
        if (m.file) {
          pane.appendChild(K.row(m.file, "A file with this email", btn(ui, "Save", "save", function () { if (ui.act("mail_save", { id: m.id }).ok) { ui.toast("Saved", m.file + " is in Downloads."); } }), ui.icon(ui.fileIcon(m.file))));
        }
        if (m.replied) { pane.appendChild(el("p", "wa-muted", "You answered this email.")); }
        if (m.link) {   // as in js/win-apps.js: a touch shows the real address first
          var holder = el("div", "wa-linkbox" + (st.shown ? " is-shown" : "")), real = el("p", "wa-real", "Real address: " + m.link), type = "mouse";
          real.id = "pw-real-" + c.win.id;
          var link = key(ui.button("wa-link", m.linkText || (m.scam ? "Click here to fix this now" : "Open the page"), function () {
            if (type === "touch" && !st.shown) { st.shown = true; holder.classList.add("is-shown"); return; }
            ui.act("mail_link", { id: m.id });
          }), "link");
          link.setAttribute("aria-describedby", real.id);
          link.addEventListener("pointerdown", function (e) { type = e.pointerType || "mouse"; });
          link.addEventListener("keydown", function () { type = "key"; });
          pane.appendChild(add(holder, link, real, el("p", "wa-muted wa-touch", "Tap once to see the real address. Tap again to open it.")));
        }
      }

      function compose() {
        var d = c.box.draft, f = el("form", "wa-form pw-form"), say = el("p", "pw-bad", st.msg), send = btn(ui, "Send", "send", null, true), to, body;
        f.noValidate = true; f.autocomplete = "off"; send.type = "submit"; say.setAttribute("role", "alert"); say.hidden = !st.msg;
        f.appendChild(el("h2", "", st.re ? "Reply" : "New email"));
        to = K.field(f, "To", box("to", d.to, function (v) { d.to = v; }));
        to.inputMode = "email"; to.setAttribute("autocapitalize", "off"); to.readOnly = !!st.re;
        if (!st.re) {
          var people = el("div", "wa-ctl");
          PEOPLE.forEach(function (p) { people.appendChild(chip(ui, p, "to-" + p, false, function () { d.to = p; to.value = p; focus(f.querySelector("[data-key='subject']")); })); people.lastChild.removeAttribute("aria-pressed"); });
          f.appendChild(people);
        }
        K.field(f, "Subject", box("subject", d.subject, function (v) { d.subject = v; })).readOnly = !!st.re;
        body = quiet(key(el("textarea", "win-input pw-text"), "body"));
        body.rows = 5; body.value = d.body; body.spellcheck = true;
        body.addEventListener("input", function () { d.body = body.value; });
        K.field(f, "Message", body);
        if (st.file) { f.appendChild(K.row(st.file.split("/").pop(), "Attached", btn(ui, "Remove", "unattach", function () { st.file = null; c.redraw(); }), ui.icon(ui.fileIcon(st.file)))); }
        add(f, say, add(el("div", "wa-ctl"), send, btn(ui, "Attach a file", "attach", function () {
          var files = attachable(ui.pc.s);
          if (!files.length) { ui.toast("Mail", "There are no files to attach."); return; }
          ui.dialog({ title: "Attach a file", choices: files.map(function (k) { return { value: k, label: k.split("/").pop() + " (in " + k.split("/").slice(0, -1).pop() + ")" }; }),
            buttons: [{ label: "Attach", main: true, fn: function (v) { st.file = v; G.setTimeout(function () { c.redraw(); focus(c.root.querySelector("[data-key='send']")); }, 0); } }, { label: "Cancel" }] });
        }), btn(ui, "Cancel", "cancel", function () { show("in", st.re === null ? undefined : st.re); })), el("p", "wa-muted", "Practice only: nothing is really sent."));
        f.addEventListener("submit", function (e) {
          e.preventDefault();
          var a = st.re ? { id: st.re, body: d.body } : { to: d.to.trim(), subject: d.subject, body: d.body };
          if (st.file) { a.attach = st.file; }
          var r = ui.act(st.re ? "mail_reply" : "mail_send", a), n = ui.pc.s.sent.length - 1;
          if (r.ok) { ui.toast("Mail", "Your email was sent."); show("sent", n); return; }
          st.msg = r.message; c.redraw();
          focus(c.root.querySelector("[data-key='" + (/subject/i.test(r.message) ? "subject" : /message/i.test(r.message) ? "body" : /address/i.test(r.message) ? "to" : "send") + "']"));
        });
        calm(c, f, say);
        pane.appendChild(f);
      }
    }
  };

  /* ---------- 8. The store's three small apps ---------- */

  var PLANTS = [["Tomatoes", "#d8352a", "T"], ["Beans", "#4f9440", "B"], ["Sunflowers", "#f7b916", "S"], ["Empty", "", ""]];
  K.define("plant-diary", {
    w: 420, h: 420,
    state: function () { return { plant: "Tomatoes", notes: [["Beans", "Sown by the fence."]] }; },
    draw: function (c) {
      var ui = c.ui, st = c.st, form = el("form", "wa-form"), what = K.field(form, "Plant", key(K.select(PLANTS.slice(0, 3).map(function (p) { return [p[0], p[0]]; }), st.plant), "plant")), save = btn(ui, "Add to the diary", "add", null, true);
      var note = K.field(form, "What did you do?", box("note", c.box.note, function (v) { c.box.note = v; }));
      note.maxLength = 80; save.type = "submit";
      what.addEventListener("change", function () { st.plant = what.value; });
      form.addEventListener("submit", function (e) {
        e.preventDefault();
        if (!note.value.trim()) { ui.toast("Plant Diary", "Write a few words first."); return; }
        st.notes.unshift([st.plant, note.value.trim()]); c.box.note = ""; c.redraw(); ui.announce("Added");
      });
      add(form, save);
      add(c.root, el("h2", "", "Plant Diary"), form);
      st.notes.forEach(function (n) { c.root.appendChild(K.row(n[0], n[1])); });
      c.root.appendChild(el("p", "wa-muted", "This is a practice app. Your notes go when you close it."));
    }
  });
  K.define("bird-quiz", K.quizApp("Bird Quiz", BIRDS));
  K.define("garden-planner", {
    w: 420, h: 440,
    state: function () { return { plant: 0, beds: [0, 0, 3, 1, 3, 3, 3, 3, 3, 3, 2, 2] }; },
    draw: function (c) {
      var ui = c.ui, st = c.st, tools = el("div", "wa-ctl"), grid = el("div", "pw-beds");
      PLANTS.forEach(function (p, i) { tools.appendChild(chip(ui, p[0], "p" + i, st.plant === i, function () { st.plant = i; c.redraw(); })); });
      st.beds.forEach(function (b, i) {
        var n = key(ui.button("pw-bed pw-bed--" + b, PLANTS[b][2], function () { st.beds[i] = st.plant; c.redraw(); }), "b" + i);
        n.setAttribute("aria-label", "Bed " + (i + 1) + ": " + PLANTS[b][0]);
        grid.appendChild(n);
      });
      add(c.root, el("h2", "", "Garden Planner"), el("p", "", "Choose a plant. Then choose a bed for it."), tools, grid, btn(ui, "Clear all", "clear", function () { st.beds = st.beds.map(function () { return 3; }); c.redraw(); }));
    }
  });
  K.define("free-pc-cleaner", K.adverts("free-pc-cleaner"));
}(typeof window !== "undefined" ? window : globalThis));
