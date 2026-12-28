/* The Windows 11 course: the other apps of the practice PC. Nothing here touches the visitor's own computer or the internet.
   Loads after js/win-course.js (see "How to write an app" there). Every change of state goes through ui.act.

   Parts of this file:
   1. Helpers: building an app, buttons, switches, progress
   2. Print dialog and print queue: WinCourse.printDialog, WinCourse.printQueue
   3. Microsoft Store
   4. Browser (made-up pages only)
   5. Mail
   6. Snipping Tool (and Win+Shift+S)
   7. Task Manager
   8. Windows Security
   9. Windows Backup
   10. Calculator, Media Player, Paint
   11. Seat Planner, Poster Maker, Film Quiz, Free Codec Pack */
(function (G) {
  "use strict";
  var WC = G.WinCourse, Run = G.WinRun, DOC = G.document;
  if (!WC) { return; }
  var REDUCE = !!(G.matchMedia && G.matchMedia("(prefers-reduced-motion: reduce)").matches);

  /* ---------- 1. Helpers ---------- */

  function el(tag, cls, text) {
    var e = DOC.createElement(tag);
    if (cls) { e.className = cls; }
    if (text !== undefined && text !== null) { e.textContent = text; }
    return e;
  }
  function add(parent) {
    var i;
    for (i = 1; i < arguments.length; i++) { if (arguments[i]) { parent.appendChild(arguments[i]); } }
    return parent;
  }
  function empty(n) { while (n.firstChild) { n.removeChild(n.firstChild); } }
  function focus(n) { if (n && n.focus) { n.focus({ preventScroll: true }); } }
  function base(p) { var a = String(p).split("/"); return a[a.length - 1]; }
  function dirOf(p) { var a = String(p).split("/"); a.pop(); return a.join("/"); }
  function ext(p) { var n = base(p), i = n.lastIndexOf("."); return i > 0 ? n.slice(i + 1).toLowerCase() : ""; }
  function key(node, k) { node.setAttribute("data-key", k); return node; }
  function btn(ui, text, k, fn, main) { return key(ui.button("win-btn" + (main ? " win-btn--main" : ""), text, fn), k); }
  function chip(ui, text, k, on, fn) { var b = key(ui.button("win-chip", text, fn), k); b.setAttribute("aria-pressed", String(!!on)); return b; }
  function sw(ui, label, k, on, fn) {
    var b = key(ui.button("wa-switch", "", function () { fn(!on); }), k);
    b.setAttribute("role", "switch");
    b.setAttribute("aria-checked", String(!!on));
    b.setAttribute("aria-label", label);
    add(b, el("span", "wa-switch-text", on ? "On" : "Off"), el("span", "wa-knob"));
    return b;
  }
  function row(title, sub, ctl, iconNode) {
    var r = el("div", "wa-row"), t = el("div", "wa-row-text");
    add(t, el("strong", "", title), sub ? el("span", "wa-muted", sub) : null);
    return add(r, iconNode, t, ctl);
  }
  function bar(label) {
    var box = el("div", "wa-busy"), track = el("div", "wa-bar");
    box.setAttribute("role", "status");
    add(track, el("span"));
    return add(box, el("span", "", label), track);
  }
  function latest(ui, id) { return ui.pc.s.wins.filter(function (w) { return w.id === id; })[0]; }

  /* Rebuild a box only when "sig" changes; the focus stays on the thing with the same data-key. */
  function sync(box, sig, fill) {
    if (box.waSig === sig) { return; }
    box.waSig = sig;
    var home = box.closest(".win-window"), a = DOC.activeElement;
    /* never pull the focus back into a window that has just gone behind: the shell would bring it to the front again */
    var had = !!a && box.contains(a) && (!home || home.classList.contains("is-front")), k = had ? a.getAttribute("data-key") : null, top = box.scrollTop;
    empty(box);
    fill();
    box.scrollTop = top;
    if (had) {
      var hit = k === null ? null : Array.prototype.filter.call(box.querySelectorAll("[data-key]"), function (n) { return n.getAttribute("data-key") === k; })[0];
      focus(hit && !hit.disabled ? hit : box);
    }
  }

  /* Another world's own screens and words (WC.worlds, js/win-course.js). A whole app: {state, watch, draw, after, stop}. */
  function own(s, what) { return WC.own(s, what); }

  /* def: {title, w, h, state(), watch(s, win), draw(c), setup(c), focus}. c: {s, win, st, ui, root, redraw, later} */
  function define(id, usual) {
    function defOf(s) { return own(s, "app-" + id) || usual; }
    function context(body) {
      var w = body.wa, c = { ui: w.ui, s: w.ui.pc.s, st: w.st, root: w.root, win: latest(w.ui, w.id), redraw: null, later: null, box: w };
      c.redraw = function () { run(body); };
      c.later = function (fn, ms) { var t = G.setTimeout(function () { if (latest(w.ui, w.id)) { fn(); } }, ms); w.timers.push(t); return t; };
      return c;
    }
    function run(body) {
      var c = context(body);
      if (!c.win) { return; }
      var def = defOf(c.s);
      sync(c.root, JSON.stringify([def.watch ? def.watch(c.s, c.win) : null, c.st, c.win.data.page, c.win.data.path]), function () { def.draw(c); });
      if (def.after) { def.after(c); }
    }
    WC.app(id, {
      title: usual.title || Run.APPS[id].name, icon: id, w: usual.w, h: usual.h,
      make: function (win, body, ui) {
        var def = defOf(ui.pc.s), root = el("div", "wa-app wa-" + id);
        root.tabIndex = -1;
        body.appendChild(root);
        body.wa = { ui: ui, id: win.id, root: root, st: def.state ? def.state() : {}, timers: [] };
        if (def.setup) { def.setup(context(body)); }
      },
      update: function (win, body) { run(body); },
      focus: function (win, body) { if (!body.contains(DOC.activeElement)) { focus((usual.focus && body.querySelector(usual.focus)) || body.wa.root); } },
      close: function (win, body) { body.wa.timers.forEach(function (t) { G.clearTimeout(t); G.clearInterval(t); }); if (usual.stop) { usual.stop(body.wa); } }
    });
  }
  /* open{app, page} chooses a page inside an app; the learner can then move about */
  function followPage(c, pages) {
    var p = c.win.data.page;
    if (p !== c.st.asked) { c.st.asked = p; if (pages.indexOf(p) >= 0) { c.st.view = p; } }
  }

  /* ---------- 2. Print dialog and print queue ---------- */

  var formNum = 0;
  function field(node, text, control) { var l = el("label", "wa-field"); add(l, el("span", "", text), control); node.appendChild(l); return control; }
  function select(list, on) {
    var sel = el("select", "win-input");
    list.forEach(function (v) { var o = el("option", "", v[1]); o.value = v[0]; o.selected = v[0] === on; sel.appendChild(o); });
    return sel;
  }
  /* what: a path or title, or {file, text} */
  function printDialog(ui, what) {
    var o = typeof what === "string" ? { file: what } : what || {}, s = ui.pc.s, file = o.file || "Untitled", text = o.text;
    var printers = s.dev.printers;
    if (!printers.length) { ui.dialog({ title: "Print", text: "Add a printer first, in Settings, Bluetooth & devices." }); return null; }
    if (text === undefined) {
      var np = s.wins.filter(function (w) { return w.app === "notepad" && (w.data.path || "Untitled") === file; }).pop();
      text = np ? np.data.text : s.fs[file] && s.fs[file].t;
    }
    var node = el("div", "wa-print"), form = el("div", "wa-form"), side = el("div", "wa-preview");
    var def = printers.filter(function (p) { return p.def; })[0] || printers[0];
    var who = field(form, "Printer", select(printers.map(function (p) { return [p.name, p.name]; }), def.name));
    var copies = field(form, "Copies", el("input", "win-input"));
    copies.type = "number"; copies.min = 1; copies.max = 99; copies.value = 1;
    var pages = field(form, "Pages", select([["all", "All pages"], ["1", "Page 1 only"]], "all"));
    var way = field(form, "Orientation", select([["portrait", "Portrait"], ["landscape", "Landscape"]], "portrait"));
    var paper = el("div", "wa-paper"), note = el("p", "wa-muted");
    paper.setAttribute("role", "img");
    add(paper, el("strong", "", base(file)));
    add(paper, el("pre", "", text !== undefined ? String(text).slice(0, 600) : "A picture of " + base(file)));
    function preview() {
      paper.classList.toggle("is-wide", way.value === "landscape");
      paper.setAttribute("aria-label", "Preview, " + way.value + ": " + base(file));
      note.textContent = "1 page. " + (Number(copies.value) || 0) + (Number(copies.value) === 1 ? " copy." : " copies.");
    }
    way.addEventListener("change", preview);
    copies.addEventListener("input", preview);
    preview();
    add(side, paper, note);
    add(node, form, side);
    return ui.dialog({ title: "Print " + base(file), node: node, buttons: [
      { label: "Print", main: true, fn: function () {
        if (!ui.act("print", { file: file, copies: Number(copies.value), pages: pages.value, orient: way.value, printer: who.value }).ok) { return false; }
        ui.toast("Printing", base(file) + " was sent to " + who.value + ".");
      } },
      { label: "Print queue", fn: function () { G.setTimeout(function () { printQueue(ui); }, 0); } },
      { label: "Cancel" }] });
  }
  function printQueue(ui) {
    var node = el("div", "wa-queue");
    node.tabIndex = -1;
    function fill() {
      var q = ui.pc.s.dev.queue;
      sync(node, "q" + (++formNum), function () {
        if (!q.length) { node.appendChild(el("p", "wa-muted", "Nothing is waiting to print.")); return; }
        q.forEach(function (j) {
          var paused = j.state === "paused", ctl = el("div", "wa-ctl");
          add(ctl, btn(ui, paused ? "Resume" : "Pause", "p" + j.id, function () { ui.act(paused ? "queue_resume" : "queue_pause", { id: j.id }); fill(); }),
            btn(ui, "Cancel", "c" + j.id, function () { ui.act("queue_cancel", { id: j.id }); fill(); }));
          node.appendChild(row(base(j.file), j.printer + ": " + (paused ? "Paused" : "Printing"), ctl));
        });
      });
    }
    fill();
    return ui.dialog({ title: "Print queue", node: node, buttons: [{ label: "Close", main: true }] });
  }
  WC.printDialog = printDialog;
  WC.printQueue = printQueue;

  /* ---------- 3. Microsoft Store ---------- */

  var SHOP = {
    "seat-planner": { by: "Reel Tools", stars: "4.6", age: "3+", cat: "Productivity", text: "Plan who sits where on film night.", perms: "No special permissions." },
    "poster-maker": { by: "Bright Paper Studio", stars: "4.4", age: "3+", cat: "Creativity", text: "Make a film poster in a minute.", perms: "Uses your Pictures folder." },
    "film-quiz": { by: "Night Owl Games", stars: "4.8", age: "7+", cat: "Games", text: "Three quick questions about films.", perms: "No special permissions." },
    paint: { by: "Microsoft Corporation", stars: "4.5", age: "3+", cat: "Creativity", text: "Draw and paint simple pictures.", perms: "Uses your Pictures folder." }
  };
  var SHOP_IDS = ["seat-planner", "poster-maker", "film-quiz", "paint"];
  function name(id) { return Run.APPS[id].name; }
  function shopOf(s) { return own(s, "shop") || { title: "Apps for film night", ids: SHOP_IDS, items: SHOP }; }

  define("store", {
    w: 640, h: 460,
    state: function () { return { view: "home", item: null, q: "", busy: null, checked: false }; },
    watch: function (s) { return [s.apps, s.net.online]; },
    draw: function (c) {
      var ui = c.ui, s = c.s, st = c.st, root = c.root, shop = shopOf(s);
      followPage(c, ["home", "updates"]);
      function go(view, item) { st.view = view; st.item = item || null; c.redraw(); focus(c.root); }
      var nav = el("nav", "wa-nav");
      nav.setAttribute("aria-label", "Store");
      add(nav, chip(ui, "Home", "home", st.view === "home", function () { st.q = ""; go("home"); }), chip(ui, "Downloads", "dl", st.view === "updates", function () { go("updates"); }));
      var search = key(el("input", "win-input wa-search"), "search");
      search.type = "search"; search.placeholder = "Search apps"; search.autocomplete = "off";
      search.setAttribute("aria-label", "Search the Store");
      search.value = st.q;
      search.addEventListener("input", function () {
        st.q = search.value; st.view = "home";
        c.redraw();
        var n = c.root.querySelector(".wa-search");
        focus(n);
      });
      nav.appendChild(search);
      root.appendChild(nav);
      if (!s.net.online) {
        var off = el("div", "wa-alert");
        off.setAttribute("role", "status");
        add(off, el("strong", "", "No internet"), el("span", "", "You cannot get or update apps until this PC is connected."),
          btn(ui, "Open network settings", "net", function () { ui.act("open", { app: "settings", page: "network" }); }));
        root.appendChild(off);
      }
      function install(id) {
        if (!c.s.net.online) { ui.act("install", { app: id, from: "store" }); return; }
        st.busy = id; c.redraw();
        c.later(function () { st.busy = null; if (!ui.pc.s.apps[id].on) { if (ui.act("install", { app: id, from: "store" }).ok) { ui.toast("Installed", name(id) + " is ready."); } } c.redraw(); }, 1200);
      }
      function actions(id) {
        if (st.busy === id) { return bar("Downloading " + name(id)); }
        if (s.apps[id].on) { return btn(ui, "Open", "open-" + id, function () { ui.act("open", { app: id }); }, true); }
        var b = btn(ui, "Install", "install-" + id, function () { install(id); }, true);
        b.disabled = !!st.busy;
        return b;
      }
      if (st.view === "app" && shop.items[st.item]) {
        var a = shop.items[st.item], page = el("div", "wa-page"), head = el("div", "wa-shop-head"), who = el("div");
        add(who, el("h2", "", name(st.item)), el("p", "wa-muted", a.by + " · " + a.cat));
        add(head, ui.icon(st.item), who);
        var facts = el("dl", "wa-facts");
        [["Rating", a.stars + " out of 5"], ["Price", "Free"], ["Age", a.age], ["Permissions", a.perms]].forEach(function (f) { add(facts, el("dt", "", f[0]), el("dd", "", f[1])); });
        add(page, btn(ui, "Back", "back", function () { go("home"); }), head, el("p", "", a.text), actions(st.item), facts,
          s.apps[st.item].on ? el("p", "wa-muted", "To remove it, go to Settings, Apps, Installed apps. Or right-click it in Start and choose Uninstall.") : null);
        root.appendChild(page);
        return;
      }
      if (st.view === "updates") {
        var up = el("div", "wa-page"), ids = Object.keys(s.apps).filter(function (i) { return s.apps[i].on && s.apps[i].update; });
        add(up, el("h2", "", "Downloads"));
        var tools = el("div", "wa-ctl");
        add(tools, btn(ui, "Check for updates", "check", function () {
          if (!ui.pc.s.net.online) { ui.toast("No internet", "Connect to Wi-Fi, then check again."); return; }
          st.busy = "check"; c.redraw();
          c.later(function () { st.busy = null; st.checked = true; c.redraw(); }, 900);
        }));
        if (ids.length) { add(tools, btn(ui, "Update all", "all", function () { ui.act("update_app", { app: "all" }); }, true)); }
        up.appendChild(tools);
        if (st.busy === "check") { up.appendChild(bar("Checking for updates")); }
        ids.forEach(function (id) { up.appendChild(row(name(id), "Update waiting", btn(ui, "Update", "up-" + id, function () { ui.act("update_app", { app: id }); }), ui.icon(ui.appIcon(id)))); });
        if (!ids.length) { up.appendChild(el("p", "wa-muted", "All your apps are up to date.")); }
        root.appendChild(up);
        return;
      }
      var home = el("div", "wa-page"), q = st.q.trim().toLowerCase();
      var hits = shop.ids.filter(function (id) { return (name(id) + " " + shop.items[id].cat + " " + shop.items[id].text).toLowerCase().indexOf(q) >= 0; });
      add(home, el("h2", "", q ? "Search results" : shop.title));
      var grid = el("div", "wa-grid");
      hits.forEach(function (id) {
        var card = key(ui.button("wa-card", "", function () { go("app", id); }), "app-" + id);
        add(card, ui.icon(id), el("strong", "", name(id)), el("span", "wa-muted", shop.items[id].stars + " stars · " + (s.apps[id].on ? "Installed" : "Free")));
        grid.appendChild(card);
      });
      home.appendChild(grid);
      if (!hits.length) { home.appendChild(el("p", "wa-muted", "No apps match. Try another word.")); }
      root.appendChild(home);
    }
  });

  /* ---------- 4. Browser ---------- */

  var HOME = "moonlight.example", CODEC = "free-codecs.example", SCARE = "pc-alert.example";
  var address = Run.tools.address;
  function isScamUrl(s, u) { var a = address(u); return s.mail.some(function (m) { return m.scam && m.link && address(m.link) === a; }); }

  define("browser", {
    w: 660, h: 460,
    state: function () { return { hist: [], typed: null, shown: null, busy: false }; },
    watch: function (s, w) { return [s.net.online, s.net.wifi, s.set.wifi, s.set.airplane, s.net.router, s.set.smartscreen, s.apps["free-codec-pack"].on, w.data.blocked, w.data.path && s.fs[w.data.path]]; },
    draw: function (c) {
      var ui = c.ui, s = c.s, st = c.st, root = c.root, url = c.win.data.page || HOME, a = address(url);
      if (st.shown !== url) { if (st.shown !== null && !st.back) { st.hist.push(st.shown); } st.back = false; st.shown = url; st.typed = null; }
      function go(to) { st.typed = null; ui.act("open", { app: "browser", page: to }); }
      function back(fallback) {
        var to = st.hist.pop() || fallback;
        if (!to) { return; }
        while (to === url && st.hist.length) { to = st.hist.pop(); }
        st.back = true; go(to);
      }
      var top = el("form", "wa-addr");
      var b = btn(ui, "", "back", function () { back(); });
      b.appendChild(ui.icon("back")); b.setAttribute("aria-label", "Back"); b.disabled = !st.hist.length;
      var r = btn(ui, "", "reload", function () { root.waSig = null; c.redraw(); ui.toast("Browser", "Page loaded again."); });
      r.appendChild(ui.icon("refresh")); r.setAttribute("aria-label", "Refresh");
      var input = key(el("input", "win-input"), "url");
      input.type = "text"; input.autocomplete = "off"; input.spellcheck = false; input.setAttribute("autocapitalize", "off");
      input.setAttribute("aria-label", "Address bar");
      input.value = st.typed !== null ? st.typed : url;
      input.addEventListener("input", function () { st.typed = input.value; });
      input.addEventListener("focus", function () { input.select(); });
      var goBtn = btn(ui, "Go", "go", null);
      goBtn.type = "submit";
      top.addEventListener("submit", function (e) { e.preventDefault(); if (input.value.trim()) { go(input.value.trim()); } });
      add(top, b, r, input, goBtn);
      root.appendChild(top);
      var marks = el("nav", "wa-marks");
      marks.setAttribute("aria-label", "Favourites");
      [["Moonlight Cinema", HOME], ["Free codecs", CODEC], ["PC alert", SCARE]].forEach(function (m) { marks.appendChild(chip(ui, m[0], "m-" + m[1], a === m[1], function () { go(m[1]); })); });
      root.appendChild(marks);
      var page = el("div", "wa-web");
      root.appendChild(page);

      if (c.win.data.path && s.fs[c.win.data.path] && url === c.win.data.path) {
        add(page, el("h2", "", base(url)), el("pre", "wa-pre", s.fs[url].t !== undefined ? s.fs[url].t : "This file cannot be shown here."));
      } else if (!s.net.online) {
        page.className += " wa-center";
        add(page, el("h2", "", "No internet"), el("p", "", "This page cannot load. Check these things:"));
        var checks = el("ul", "wa-checks");
        [[!s.set.airplane, "Airplane mode is off"], [s.set.wifi, "Wi-Fi is on"], [!!s.net.wifi, "You are connected to a network"], [s.net.router === "ok", "The router is working"]].forEach(function (k) {
          add(checks, add(el("li", k[0] ? "" : "is-bad"), ui.icon(k[0] ? "tick-circle" : "error"), el("span", "", (k[0] ? "OK: " : "Check: ") + k[1])));
        });
        add(page, checks, btn(ui, "Open network settings", "net", function () { ui.act("open", { app: "settings", page: "network" }); }, true));
      } else if (isScamUrl(s, url) && s.set.smartscreen) {
        page.className += " wa-danger";
        page.setAttribute("role", "alert");
        add(page, ui.icon("warning"), el("h2", "", "This site has been reported as unsafe"),
          el("p", "", "Microsoft Defender SmartScreen blocked it. It may try to steal your password."),
          el("p", "wa-url", address(url)), btn(ui, "Go back", "goback", function () { back(HOME); }, true));
      } else if (isScamUrl(s, url)) {
        add(page, el("h2", "", "Pay Office sign in"), el("p", "wa-url", address(url)),
          el("p", "", "This page asks for your password. Look at the address: it is not the cinema's. Never type a password here."),
          btn(ui, "Go back", "goback", function () { back(HOME); }, true));
      } else if (a === HOME || a === HOME + "/films") {
        var hero = el("div", "wa-hero");
        add(hero, el("h2", "", "Moonlight Cinema"), el("p", "", "One screen, warm seats, fresh popcorn."));
        var t = el("table", "wa-times");
        add(t, el("caption", "", "Film times this week"));
        [["14:00", "The Paper Boat", "All ages"], ["17:00", "Night Train", "12+"], ["20:00", "Star Harbour", "All ages"]].forEach(function (f) {
          add(t, add(el("tr"), el("td", "", f[0]), el("td", "", f[1]), el("td", "", f[2])));
        });
        add(page, hero, t, el("p", "wa-muted", "Snacks at the counter. Ask Omar."));
      } else if (a === CODEC) {
        page.className += " wa-pushy";
        add(page, el("h2", "", "FREE CODEC PACK!!!"), el("p", "", "Your videos will NOT play without it! 100% FREE! Only 3 left today!"));
        var get = function (k, text) {
          return btn(ui, text, k, function () {
            if (!ui.pc.s.net.online) { return; }
            if (ui.pc.s.apps["free-codec-pack"].on) { ui.toast("Already installed", "Free Codec Pack is on this PC. It should be removed."); return; }
            if (ui.pc.s.set.smartscreen) {
              ui.pc.act("install", { app: "free-codec-pack", from: "web" });
              ui.dialog({ title: "Windows protected your PC", text: "This app might put your PC at risk.\nMicrosoft Defender SmartScreen stopped an app it does not know.\n\nApp: free-codec-pack.exe\nPublisher: Unknown",
                buttons: [{ label: "Don't run", main: true }] });
              return;
            }
            if (ui.act("install", { app: "free-codec-pack", from: "web" }).ok) { ui.toast("Installed", "Something was installed. Check Windows Security."); }
          });
        };
        add(page, get("get1", "⬇ DOWNLOAD NOW"), get("get2", "▶ PLAY VIDEO (install first)"),
          btn(ui, "No thanks, take me back", "nothanks", function () { back(HOME); }));
      } else if (a === SCARE) {
        page.className += " wa-scare";
        add(page, ui.icon("warning"), el("h2", "", "Your PC has a virus! Call this number"), el("p", "wa-phone", "01632 960123"),
          el("p", "", "Do not close this window! Your photos and passwords are in danger. Our expert is waiting."));
        add(page, btn(ui, "Call now", "call", function () {
          ui.dialog({ title: "Stop and think", text: "A web page cannot check your PC. Real Windows warnings never ask you to phone.\nDo not call. Close the page." });
        }), btn(ui, "Close this page", "closepage", function () { ui.act("close", { id: c.win.id, app: "browser" }); }));
      } else {
        page.className += " wa-center";
        add(page, el("h2", "", "Page not found"), el("p", "", "The practice PC has only a few pages."), el("p", "wa-muted", "Check the spelling of the address, or choose a favourite above."),
          btn(ui, "Go to Moonlight Cinema", "home", function () { go(HOME); }, true));
      }
    }
  });

  /* ---------- 5. Mail ---------- */

  define("mail", {
    w: 680, h: 440,
    state: function () { return { sel: null, shown: false }; },
    watch: function (s) { return s.mail; },
    draw: function (c) {
      var ui = c.ui, st = c.st, inbox = c.s.mail.filter(function (m) { return m.state === "in"; });
      var cur = inbox.filter(function (m) { return m.id === st.sel; })[0] || null;
      var wrap = el("div", "wa-mailbox" + (cur ? " has-open" : "")), list = el("div", "wa-inbox"), pane = el("div", "wa-read");
      add(list, el("h2", "", "Inbox (" + inbox.length + ")"));
      inbox.forEach(function (m) {
        var b = key(ui.button("wa-msg" + (m.read ? "" : " is-new"), "", function () {
          st.sel = m.id; st.shown = false;
          ui.act("mail_open", { id: m.id });
          c.redraw();
          focus(c.root.querySelector(".wa-read"));
        }), "m-" + m.id);
        if (cur === m) { b.setAttribute("aria-current", "true"); }
        add(b, el("strong", "", m.from), el("span", "", m.subject), m.read ? null : el("span", "wa-tag", "New"));
        list.appendChild(b);
      });
      if (!inbox.length) { list.appendChild(el("p", "wa-muted", "Your inbox is empty.")); }
      key(pane, "pane"); pane.tabIndex = -1;
      if (!cur) { pane.appendChild(el("p", "wa-muted", "Choose an email to read it.")); }
      else {
        var tools = el("div", "wa-ctl");
        function remove(act) {
          var i = inbox.indexOf(cur), next = inbox[i + 1] || inbox[i - 1];
          st.sel = null;
          if (ui.act(act, { id: cur.id }).ok) {
            ui.toast("Mail", act === "mail_report" ? "Reported as phishing and moved out of your inbox." : "Email deleted.");
            focus((next && c.root.querySelector("[data-key='m-" + next.id + "']")) || c.root);
          }
        }
        add(tools, btn(ui, "Back", "close", function () { st.sel = null; c.redraw(); focus(c.root); }),
          btn(ui, "Delete", "del", function () { remove("mail_delete"); }), btn(ui, "Report phishing", "rep", function () { remove("mail_report"); }));
        tools.firstChild.classList.add("wa-back");
        add(pane, tools, el("h2", "", cur.subject), add(el("p", "wa-from"), el("strong", "", cur.from), el("span", "wa-url", "<" + cur.addr + ">")), el("p", "", cur.body));
        if (cur.link) {
          var box = el("div", "wa-linkbox" + (st.shown ? " is-shown" : "")), real = el("p", "wa-real", "Real address: " + cur.link);
          real.id = "wa-real-" + c.win.id;
          var type = "mouse";
          var link = key(ui.button("wa-link", cur.scam ? "Click here to fix your pay" : "See this week's films", function () {
            if (type === "touch" && !st.shown) { st.shown = true; box.classList.add("is-shown"); return; }
            ui.act("mail_link", { id: cur.id });
          }), "link");
          link.setAttribute("aria-describedby", real.id);
          link.addEventListener("pointerdown", function (e) { type = e.pointerType || "mouse"; });
          link.addEventListener("keydown", function () { type = "key"; });
          add(box, link, real, el("p", "wa-muted wa-touch", "Tap once to see the real address. Tap again to open it."));
          pane.appendChild(box);
        }
      }
      add(wrap, list, pane);
      c.root.appendChild(wrap);
    }
  });

  /* ---------- 6. Snipping Tool ---------- */

  var MODES = [["rect", "Rectangle"], ["window", "Window"], ["full", "Full screen"], ["free", "Freeform"]];
  var snipMode = "rect", over = null;

  function visibleWins(desk) {
    var d = desk.getBoundingClientRect();
    return Array.prototype.filter.call(desk.querySelectorAll(".win-window"), function (n) { return !n.hidden && n.getAttribute("data-app") !== "snip"; })
      .sort(function (a, b) { return Number(a.style.zIndex) - Number(b.style.zIndex); })
      .map(function (n) {
        var r = n.getBoundingClientRect(), t = n.querySelector(".win-title-text");
        return { app: n.getAttribute("data-app"), box: [Math.round(r.left - d.left), Math.round(r.top - d.top), Math.round(r.width), Math.round(r.height)], title: t ? t.textContent : "" };
      });
  }
  function picture(desk) {
    var d = desk.getBoundingClientRect(), bar = desk.querySelector(".win-bar"), b = bar ? bar.getBoundingClientRect() : null;
    return { size: [Math.round(d.width), Math.round(d.height)], bar: b ? [Math.round(b.left - d.left), Math.round(b.top - d.top), Math.round(b.width), Math.round(b.height)] : null,
      wins: visibleWins(desk).map(function (w) { return [w.title].concat(w.box); }) };
  }
  function closeOverlay() {
    if (!over) { return; }
    var o = over;
    over = null;
    G.clearTimeout(o.timer);
    if (o.node.parentNode) { o.node.parentNode.removeChild(o.node); }
  }
  function showSnip(ui) {
    var w = ui.pc.s.wins.filter(function (x) { return x.app === "snip"; }).pop();
    if (!w || w.state === "min" || w.desk !== ui.pc.s.desk || ui.pc.s.wins[ui.pc.s.wins.length - 1] !== w) { ui.act("open", { app: "snip" }); }
    var b = ui.root.querySelector(".win-window[data-app='snip'] [data-key='new']");
    focus(b);
  }
  function capture(ui, mode, of) {
    closeOverlay();
    if (ui.act("snip", { mode: mode, of: of }).ok) { showSnip(ui); ui.toast("Snip taken", "It is on the clipboard. Save it to keep it."); }
  }
  function overlay(ui) {
    var desk = ui.root;
    closeOverlay();
    ui.closeAll();
    var node = el("div", "wa-over"), tools = el("div", "wa-over-bar"), mark = el("div", "wa-over-mark"), line = DOC.createElementNS("http://www.w3.org/2000/svg", "svg");
    node.setAttribute("role", "dialog");
    node.setAttribute("aria-label", "Snipping Tool: choose what to capture");
    node.tabIndex = -1;
    mark.hidden = true;
    line.setAttribute("class", "wa-over-line");
    over = { node: node, pc: ui.pc, timer: null };
    function pic(area, path, what) { var p = picture(desk); p.area = area || [0, 0, p.size[0], p.size[1]]; if (path) { p.path = path; } p.what = what; return p; }
    function frontBox() {
      var list = visibleWins(desk);
      return list.length ? list[list.length - 1] : null;
    }
    function draw() {
      empty(tools);
      Array.prototype.slice.call(node.querySelectorAll(".wa-over-win")).forEach(function (n) { node.removeChild(n); });
      MODES.forEach(function (m) {
        tools.appendChild(chip(ui, m[1], m[0], snipMode === m[0], function () {
          snipMode = m[0];
          if (m[0] === "full") { capture(ui, "full", pic(null, null, "screen")); return; }
          draw(); focus(tools.querySelector("[data-key='" + m[0] + "']"));
        }));
      });
      add(tools, el("span", "wa-over-gap"), btn(ui, "Whole screen", "whole", function () { capture(ui, "full", pic(null, null, "screen")); }, true),
        btn(ui, "This window", "this", function () {
          var f = frontBox();
          if (!f) { ui.toast("No window", "Open a window first, or choose Whole screen."); return; }
          capture(ui, "window", pic(f.box, null, f.app));
        }), btn(ui, "Cancel", "cancel", function () { closeOverlay(); showSnip(ui); }));
      tools.appendChild(el("p", "wa-over-hint", snipMode === "window" ? "Choose a window." : snipMode === "free" ? "Draw round the part you want." : "Drag over the part you want."));
      if (snipMode === "window") {
        visibleWins(desk).forEach(function (w) {
          var b = ui.button("wa-over-win", "", function () { capture(ui, "window", pic(w.box, null, w.app)); });
          b.setAttribute("aria-label", "Capture " + w.title);
          b.style.left = w.box[0] + "px"; b.style.top = w.box[1] + "px"; b.style.width = w.box[2] + "px"; b.style.height = w.box[3] + "px";
          node.insertBefore(b, tools);
        });
      }
    }
    var from = null, pts = [];
    function at(e) {
      var d = desk.getBoundingClientRect();
      return [Math.round(Math.max(0, Math.min(d.width, e.clientX - d.left))), Math.round(Math.max(0, Math.min(d.height, e.clientY - d.top)))];
    }
    function areaOf(list) {
      var x = list.map(function (p) { return p[0]; }), y = list.map(function (p) { return p[1]; }), l = Math.min.apply(null, x), t = Math.min.apply(null, y);
      return [l, t, Math.max.apply(null, x) - l, Math.max.apply(null, y) - t];
    }
    node.addEventListener("pointerdown", function (e) {
      if (e.target !== node && e.target !== line) { return; }
      if (snipMode !== "rect" && snipMode !== "free") { return; }
      e.preventDefault();
      from = at(e); pts = [from];
      try { node.setPointerCapture(e.pointerId); } catch (err) { /* still works */ }
    });
    node.addEventListener("pointermove", function (e) {
      if (!from) { return; }
      var p = at(e);
      if (snipMode === "rect") {
        var a = areaOf([from, p]);
        mark.hidden = false;
        mark.style.left = a[0] + "px"; mark.style.top = a[1] + "px"; mark.style.width = a[2] + "px"; mark.style.height = a[3] + "px";
      } else {
        pts.push(p);
        line.innerHTML = "<polygon points='" + pts.join(" ") + "'/>";
      }
    });
    node.addEventListener("pointerup", function (e) {
      if (!from) { return; }
      var p = at(e), list = snipMode === "rect" ? [from, p] : pts.concat([p]), a = areaOf(list);
      from = null; mark.hidden = true; line.innerHTML = "";
      if (a[2] < 12 || a[3] < 12) { return; }
      capture(ui, snipMode, pic(a, snipMode === "free" ? list.filter(function (q, i) { return i % 3 === 0 || i === list.length - 1; }) : null, "area"));
    });
    node.addEventListener("pointercancel", function () { from = null; mark.hidden = true; line.innerHTML = ""; });
    node.addEventListener("keydown", function (e) {
      e.stopPropagation();
      if (e.key === "Escape") { e.preventDefault(); closeOverlay(); showSnip(ui); }
    });
    add(node, line, mark, tools);
    desk.appendChild(node);
    draw();
    G.setTimeout(function () { if (over && over.node === node) { focus(tools.querySelector("[data-key='whole']")); } }, 30);
  }

  /* Win+Shift+S: the shell opens this app and logs "key". An effect sees the new log entry and starts the capture. */
  WC.effect(function (s, desk, ui) {
    var last = s.log[s.log.length - 1] || null;
    if (over && (over.pc !== ui.pc && over.node.parentNode === desk || s.power !== "on" && over.node.parentNode === desk)) { closeOverlay(); }
    if (desk.waPc !== ui.pc) { desk.waPc = ui.pc; desk.waLast = last; return; }
    if (last === desk.waLast) { return; }
    desk.waLast = last;
    if (last && last[0] === "key" && last[1].combo === "win+shift+s" && s.power === "on") { overlay(ui); }
  });

  function esc(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;"); }
  /* A picture with no saved details (PrtScn, or a task's solution) is drawn from the open windows. */
  function fromState(s) {
    var wins = s.wins.filter(function (w) { return w.app !== "snip" && w.desk === s.desk && w.state !== "min"; });
    return { size: [800, 500], area: [0, 0, 800, 500], bar: [0, 456, 800, 44], wins: wins.map(function (w) {
      var full = w.state === "max";
      return [Run.APPS[w.app].name, full ? 0 : w.x * 8, full ? 0 : w.y * 4.56, full ? 800 : w.w * 8, full ? 456 : w.h * 4.56];
    }) };
  }
  function snipSvg(p, marked, strokes) {
    var W = p.size[0], H = p.size[1], a = p.area, clip, open, close;
    var o = "<rect width='" + W + "' height='" + H + "' class='wa-pic-bg'/><circle cx='" + W * 0.82 + "' cy='" + H * 0.2 + "' r='" + H * 0.09 + "' class='wa-pic-moon'/>";
    p.wins.forEach(function (w) {
      o += "<rect x='" + w[1] + "' y='" + w[2] + "' width='" + w[3] + "' height='" + w[4] + "' rx='10' class='wa-pic-win'/>" +
        "<rect x='" + w[1] + "' y='" + w[2] + "' width='" + w[3] + "' height='36' rx='10' class='wa-pic-title'/>" +
        "<text x='" + (w[1] + 14) + "' y='" + (w[2] + 25) + "' class='wa-pic-text'>" + esc(String(w[0]).slice(0, Math.max(3, Math.floor(w[3] / 10)))) + "</text>";
      [0, 1, 2].forEach(function (i) { if (w[4] > 80 + i * 26) { o += "<rect x='" + (w[1] + 18) + "' y='" + (w[2] + 54 + i * 26) + "' width='" + w[3] * (0.7 - i * 0.14) + "' height='10' rx='5' class='wa-pic-line'/>"; } });
    });
    if (p.bar) {
      o += "<rect x='" + p.bar[0] + "' y='" + p.bar[1] + "' width='" + p.bar[2] + "' height='" + p.bar[3] + "' class='wa-pic-title'/>";
      [-2, -1, 0, 1, 2].forEach(function (i) { o += "<circle cx='" + (p.bar[0] + p.bar[2] / 2 + i * Math.min(36, p.bar[2] / 8)) + "' cy='" + (p.bar[1] + p.bar[3] / 2) + "' r='" + Math.min(p.bar[2], p.bar[3]) * 0.26 + "' class='wa-pic-dot'/>"; });
    }
    /* only what was inside the chosen part shows */
    var id = "wa-clip-" + (++formNum);
    clip = "<clipPath id='" + id + "'>" + (p.path ? "<polygon points='" + p.path.join(" ") + "'/>" : "<rect x='" + a[0] + "' y='" + a[1] + "' width='" + a[2] + "' height='" + a[3] + "'/>") + "</clipPath>";
    open = "<g clip-path='url(#" + id + ")'>"; close = "</g>";
    var unit = Math.max(a[2], a[3]) / 100, pen = "";
    if (marked && !strokes.length) { pen = "<ellipse cx='" + (a[0] + a[2] / 2) + "' cy='" + (a[1] + a[3] / 2) + "' rx='" + a[2] * 0.32 + "' ry='" + a[3] * 0.26 + "' class='wa-pic-pen' stroke-width='" + unit + "'/>"; }
    strokes.forEach(function (s) { pen += "<polyline points='" + s.join(" ") + "' class='wa-pic-pen' stroke-width='" + unit + "'/>"; });
    return "<svg viewBox='" + a.join(" ") + "' preserveAspectRatio='xMidYMid meet' aria-hidden='true' focusable='false'>" + clip + open + o + close + pen + "</svg>";
  }

  define("snip", {
    w: 520, h: 420, focus: "[data-key='new']",
    state: function () { return { delay: 0, pen: false, strokes: [], name: null, waiting: false }; },
    watch: function (s) { return [s.shots, s.clip.now && s.clip.now.image]; },
    setup: function (c) { c.box.shot = null; },
    draw: function (c) {
      var ui = c.ui, st = c.st, shot = c.s.shots, root = c.root;
      var sig = shot ? JSON.stringify([shot.name, shot.mode, shot.of]) : null;
      if (sig !== st.name) { st.name = sig; st.strokes = []; st.pen = false; c.box.drawn = shot ? shot.of || fromState(c.s) : null; }
      var tools = el("div", "wa-tools");
      var mode = select(MODES, snipMode);
      mode.setAttribute("aria-label", "Snip mode"); key(mode, "mode");
      mode.addEventListener("change", function () { snipMode = mode.value; });
      var delay = select([["0", "No delay"], ["3", "3 seconds"], ["5", "5 seconds"]], String(st.delay));
      delay.setAttribute("aria-label", "Delay"); key(delay, "delay");
      delay.addEventListener("change", function () { st.delay = Number(delay.value); });
      var start = btn(ui, "+ New", "new", function () {
        function go() {
          st.waiting = false; c.redraw();
          if (snipMode === "full") { var p = picture(ui.root); p.area = [0, 0, p.size[0], p.size[1]]; p.what = "screen"; capture(ui, "full", p); }
          else { overlay(ui); }
        }
        if (!st.delay) { go(); return; }
        st.waiting = true; c.redraw();
        ui.announce("Snip in " + st.delay + " seconds");
        c.later(go, st.delay * 1000);
      }, true);
      add(tools, start, mode, delay);
      root.appendChild(tools);
      if (st.waiting) { root.appendChild(bar("Get ready. The snip starts soon.")); }
      if (!shot) {
        add(root, add(el("div", "wa-center"), el("p", "", "Press New to take a picture of part of the screen."), el("p", "wa-muted", "On a real PC you can also press Windows key + Shift + S.")));
        return;
      }
      var acts = el("div", "wa-ctl wa-tools");
      var penBtn = chip(ui, "Pen", "pen", st.pen, function () { st.pen = !st.pen; if (st.pen && !c.s.shots.marked) { ui.act("snip_mark"); } c.redraw(); });
      function fileName() {
        var stem = shot.name.replace(/\.png$/, ""), n = stem, i = 2;
        while (c.s.fs["Pictures/" + n + ".png"]) { n = stem + " (" + (i++) + ")"; }
        return n + ".png";
      }
      function saved(path) { if (ui.act("snip_save", { path: path }).ok) { ui.toast("Saved", base(path) + " is in " + dirOf(path) + "."); return true; } return false; }
      add(acts, penBtn, btn(ui, "Save", "save", function () { saved("Pictures/" + fileName()); }), btn(ui, "Save as", "saveas", function () {
        if (WC.pickFolder) { WC.pickFolder(ui, { title: "Save as", start: "Pictures", name: fileName() }, function (dir, n) { return saved(dir + "/" + n); }); }
        else { ui.dialog({ title: "Save as", text: "Saving in Pictures. Type a name.", input: fileName(), buttons: [{ label: "Save", main: true, fn: function (v) { return saved("Pictures/" + v); } }, { label: "Cancel" }] }); }
      }), btn(ui, "Copy", "copy", function () {
        var now = ui.pc.s.clip.now;
        if (now && now.image === shot.name) { ui.toast("Copied", "The picture is on the clipboard."); }
        else { ui.toast("Not copied", "Something else is on the clipboard now. Take the snip again."); }
      }));
      root.appendChild(acts);
      var view = el("div", "wa-shot" + (st.pen ? " is-pen" : ""));
      view.setAttribute("role", "img");
      view.setAttribute("aria-label", "Your snip: " + (MODES.filter(function (m) { return m[0] === shot.mode; })[0] || ["", "picture"])[1] + (shot.marked ? ", with pen marks" : ""));
      view.innerHTML = snipSvg(c.box.drawn, shot.marked, st.strokes);
      var stroke = null;
      function point(e) {
        var svg = view.firstChild, m = svg.getScreenCTM(), p = svg.createSVGPoint();
        p.x = e.clientX; p.y = e.clientY;
        p = p.matrixTransform(m.inverse());
        return [Math.round(p.x), Math.round(p.y)];
      }
      view.addEventListener("pointerdown", function (e) {
        if (!st.pen) { return; }
        e.preventDefault(); stroke = [point(e)];
        try { view.setPointerCapture(e.pointerId); } catch (err) { /* still draws */ }
      });
      view.addEventListener("pointermove", function (e) {
        if (!stroke) { return; }
        stroke.push(point(e));
        view.innerHTML = snipSvg(c.box.drawn, true, st.strokes.concat([stroke]));
      });
      view.addEventListener("pointerup", function () { if (stroke && stroke.length > 1) { st.strokes.push(stroke); c.redraw(); } stroke = null; });
      root.appendChild(view);
      root.appendChild(el("p", "wa-muted", shot.saved ? "Saved as " + base(shot.saved) + " in " + dirOf(shot.saved) + "." : "Not saved yet."));
    }
  });

  /* ---------- 7. Task Manager ---------- */

  var TM = [["processes", "Processes"], ["startup", "Startup apps"], ["performance", "Performance"]];
  function graph(label, now, unit) {
    var shape = [0.8, 0.95, 0.7, 1.1, 0.9, 1.2, 0.85, 1.05, 0.9, 1], pts = shape.map(function (k, i) { return (i * 200 / 9).toFixed(0) + "," + (58 - Math.min(100, now * k) * 0.54).toFixed(1); });
    var box = el("div", "wa-graph"), pic = el("div");
    pic.innerHTML = "<svg viewBox='0 0 200 60' preserveAspectRatio='none' aria-hidden='true' focusable='false'><path d='M0 30H200M50 0V60M100 0V60M150 0V60' class='wa-graph-grid'/><polyline points='" + pts.join(" ") + "' class='wa-graph-line'/></svg>";
    return add(box, el("h3", "", label + ": " + unit), pic);
  }
  /* Performance page of a PC with known parts (s.specs): one button for each part, then its graph and facts. */
  function partsOf(c, page, cpu, mem) {
    var ui = c.ui, st = c.st, sp = c.s.specs, load = sp.load || {}, nav = el("nav", "wa-nav"), parts = [["cpu", "CPU"], ["ram", "Memory"]], facts, used, k;
    sp.disks.forEach(function (d, i) { parts.push(["disk" + i, "Disk " + i]); });
    parts.push(["gpu", "GPU"]);
    nav.setAttribute("aria-label", "Parts of the PC");
    parts.forEach(function (p) { nav.appendChild(chip(ui, p[1], "part-" + p[0], st.part === p[0], function () { st.part = p[0]; c.redraw(); })); });
    page.appendChild(nav);
    if (st.part === "ram") {
      used = Math.min(sp.ram.gb * 0.98, (load.mem || 0) + mem / 1024);
      page.appendChild(graph("Memory", Math.round(used / sp.ram.gb * 100), used.toFixed(1) + " of " + sp.ram.gb + " GB (" + Math.round(used / sp.ram.gb * 100) + "%)"));
      facts = [["In use", used.toFixed(1) + " GB"], ["Available", (sp.ram.gb - used).toFixed(1) + " GB"], ["Speed", sp.ram.speed + " MT/s"], ["Slots used", sp.ram.used + " of " + sp.ram.slots], ["Form factor", sp.ram.form]];
    } else if (st.part.indexOf("disk") === 0) {
      k = sp.disks[Number(st.part.slice(4))];
      page.appendChild(graph(st.part === "disk0" ? "Disk 0 (C:)" : "Disk " + st.part.slice(4), k.active || 1, (k.active || 1) + "% active time"));
      facts = [["Type", k.type + (k.bus ? " (" + k.bus + ")" : "")], ["Capacity", k.gb + " GB"], ["System disk", st.part === "disk0" ? "Yes" : "No"]];
    } else if (st.part === "gpu") {
      page.appendChild(graph("GPU", load.gpu || 3, (load.gpu || 3) + "%"));
      facts = [["Name", sp.gpu.name], ["Shared GPU memory", (sp.ram.gb / 2).toFixed(1) + " GB"]];
      if (sp.gpu.gb) { facts.splice(1, 0, ["Dedicated GPU memory", sp.gpu.gb.toFixed(1) + " GB"]); }
    } else {
      cpu = Math.min(100, cpu + (load.cpu || 0));
      page.appendChild(graph("CPU", cpu, cpu + "%"));
      facts = [["Name", sp.cpu.name], ["Base speed", sp.cpu.ghz.toFixed(2) + " GHz"], ["Cores", sp.cpu.cores], ["Logical processors", sp.cpu.threads]];
    }
    facts.forEach(function (f) { page.appendChild(row(f[0], String(f[1]), null)); });
  }
  define("taskmgr", {
    w: 560, h: 420,
    state: function () { return { view: "processes", part: "cpu", sel: null, sort: "name", desc: false }; },
    watch: function (s) { return [s.run, s.apps]; },
    draw: function (c) {
      var ui = c.ui, s = c.s, st = c.st, root = c.root;
      followPage(c, ["processes", "startup", "performance"]);
      var nav = el("nav", "wa-nav");
      nav.setAttribute("aria-label", "Task Manager pages");
      TM.forEach(function (t) { nav.appendChild(chip(ui, t[1], t[0], st.view === t[0], function () { st.view = t[0]; c.redraw(); })); });
      root.appendChild(nav);
      var page = el("div", "wa-page");
      root.appendChild(page);
      if (st.view === "processes") {
        var run = s.run.slice().sort(function (a, b) {
          var d = st.sort === "name" ? a.name.localeCompare(b.name) : a[st.sort] - b[st.sort];
          return st.desc ? -d : d;
        });
        var cur = run.filter(function (r) { return r.name === st.sel; })[0];
        function end() { if (cur && ui.act("end_task", { name: cur.name }).ok) { st.sel = null; c.redraw(); } }
        var endBtn = btn(ui, "End task", "end", end, true);
        endBtn.disabled = !cur;
        add(page, add(el("div", "wa-ctl"), endBtn, el("span", "wa-muted", cur ? cur.name + " selected" : "Select a program first")));
        var head = el("div", "wa-proc wa-proc--head");
        [["name", "Name"], ["cpu", "CPU"], ["mem", "Memory"]].forEach(function (h) {
          var b = key(ui.button("wa-th", h[1] + (st.sort === h[0] ? (st.desc ? " ▼" : " ▲") : ""), function () {
            if (st.sort === h[0]) { st.desc = !st.desc; } else { st.sort = h[0]; st.desc = h[0] !== "name"; }
            c.redraw();
          }), "h-" + h[0]);
          b.setAttribute("aria-label", "Sort by " + h[1]);
          head.appendChild(b);
        });
        page.appendChild(head);
        var list = el("div", "wa-procs");
        run.forEach(function (r) {
          var b = key(ui.button("wa-proc" + (r.stuck ? " is-stuck" : ""), "", function () { st.sel = r.name; c.redraw(); }), "p-" + r.name);
          b.setAttribute("aria-pressed", String(st.sel === r.name));
          var nm = el("span", "wa-proc-name", r.name);
          if (r.stuck) { nm.appendChild(el("em", "", "Not responding")); }
          add(b, nm, el("span", "", r.cpu + "%"), el("span", "", r.mem + " MB"));
          b.addEventListener("keydown", function (e) {
            if (e.key === "Delete") { e.preventDefault(); e.stopPropagation(); st.sel = r.name; cur = r; end(); }
            else if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); focus(e.key === "ArrowDown" ? b.nextSibling : b.previousSibling); }
          });
          list.appendChild(b);
        });
        page.appendChild(list);
      } else if (st.view === "startup") {
        add(page, el("p", "wa-muted", "These apps can start when you sign in. Turning off ones you do not need makes starting faster."));
        Object.keys(s.apps).filter(function (id) { return s.apps[id].on && (!Run.APPS[id].builtin || id === "mail" || id === "player" || s.apps[id].startup); }).forEach(function (id) {
          page.appendChild(row(name(id), s.apps[id].startup ? "Enabled" : "Disabled", sw(ui, name(id) + " starts at sign in", "st-" + id, s.apps[id].startup, function (on) { ui.act("startup", { app: id, on: on }); }), ui.icon(ui.appIcon(id))));
        });
      } else {
        var cpu = 0, mem = 0;
        s.run.forEach(function (r) { cpu += r.cpu; mem += r.mem; });
        cpu = Math.min(100, cpu);
        if (s.specs) { partsOf(c, page, cpu, mem); return; }
        add(page, graph("CPU", cpu, cpu + "%"), graph("Memory", Math.round(mem / 81.92), (mem / 1024).toFixed(1) + " of 8.0 GB"), el("p", "wa-muted", s.run.length + " programs running."));
      }
    }
  });

  /* ---------- 8. Windows Security ---------- */

  var SEC = [["home", "Home", "home"], ["virus", "Virus & threat protection", "security"], ["firewall", "Firewall & network protection", "wifi"],
    ["app", "App & browser control", "browser"], ["account", "Account protection", "person"], ["health", "Device performance & health", "pc"]];

  define("security", {
    w: 600, h: 450,
    state: function () { return { view: "home", options: false, kind: "full", busy: null, done: null }; },
    watch: function (s) { return [s.sec, s.set.realtime, s.set.firewall, s.set.smartscreen, s.store.free]; },
    draw: function (c) {
      var ui = c.ui, s = c.s, st = c.st, root = c.root;
      followPage(c, SEC.map(function (x) { return x[0]; }));
      function go(v) { st.view = v; st.done = null; c.redraw(); focus(c.root); }
      function turnOn(k) { return btn(ui, "Turn on", "on-" + k, function () { ui.act("set", { key: k, value: true }); }, true); }
      var bad = {
        virus: s.sec.threats.length ? "Threats found. Action needed." : !s.set.realtime ? "Real-time protection is off." : "",
        firewall: s.set.firewall ? "" : "The firewall is off.",
        app: s.set.smartscreen ? "" : "SmartScreen is off.", account: "", health: ""
      };
      var fix = { virus: "realtime", firewall: "firewall", app: "smartscreen" };
      if (st.view !== "home") { root.appendChild(add(el("div", "wa-nav"), btn(ui, "Home", "home", function () { go("home"); }))); }
      var page = el("div", "wa-page");
      root.appendChild(page);
      var entry = SEC.filter(function (x) { return x[0] === st.view; })[0];
      add(page, el("h2", "", st.view === "home" ? "Security at a glance" : entry[1]));
      function alert(text, k) {
        var a = el("div", "wa-alert");
        a.setAttribute("role", "status");
        add(a, ui.icon("warning"), el("strong", "", text), k ? turnOn(k) : null);
        page.appendChild(a);
      }
      if (st.view === "home") {
        SEC.slice(1).forEach(function (x) {
          var id = x[0], wrong = bad[id], r = el("div", "wa-sec" + (wrong ? " is-bad" : ""));
          var open = key(ui.button("wa-sec-open", "", function () { go(id); }), "s-" + id);
          add(open, ui.icon(x[2]), add(el("span", "wa-row-text"), el("strong", "", x[1]),
            add(el("span", "wa-state"), ui.icon(wrong ? "error" : "tick-circle"), el("span", "", wrong || "No action needed."))));
          r.appendChild(open);
          if (wrong && fix[id] && !s.set[fix[id]]) { r.appendChild(turnOn(fix[id])); }
          page.appendChild(r);
        });
      } else if (st.view === "virus") {
        if (!s.set.realtime) { alert("Real-time protection is off. Your PC is not being watched.", "realtime"); }
        function scan(kind) {
          function run() {
            st.busy = kind; st.done = null; c.redraw();
            c.later(function () {
              st.busy = null; st.done = kind;
              ui.act("scan", { kind: kind });
              c.redraw();
            }, kind === "full" ? 2000 : 1200);
          }
          if (kind !== "offline") { run(); return; }
          ui.dialog({ title: "Offline scan", text: "Save your work first. The PC restarts to scan before Windows starts.",
            buttons: [{ label: "Scan", main: true, fn: function () { if (ui.act("scan", { kind: "offline" }).ok) { ui.toast("Offline scan", "The PC is restarting."); } } }, { label: "Cancel" }] });
        }
        add(page, el("h3", "", "Current threats"));
        s.sec.threats.forEach(function (t) {
          var r = row(t.name, t.file, btn(ui, "Remove", "rm-" + t.name, function () { if (ui.act("threat_remove", { name: t.name }).ok) { ui.toast("Threat removed", t.name); } }, true), ui.icon("warning"));
          r.classList.add("is-bad");
          page.appendChild(r);
        });
        if (!s.sec.threats.length) { page.appendChild(el("p", "", st.done ? "Scan finished. No current threats." : "No current threats.")); }
        if (st.busy) { page.appendChild(bar(st.busy === "full" ? "Full scan running" : "Quick scan running")); }
        else {
          add(page, add(el("div", "wa-ctl"), btn(ui, "Quick scan", "quick", function () { scan("quick"); }, true),
            btn(ui, "Scan options", "options", function () { st.options = !st.options; c.redraw(); })));
        }
        if (st.options && !st.busy) {
          var group = el("fieldset", "wa-choices");
          add(group, el("legend", "", "Scan options"));
          [["quick", "Quick scan", "The places where threats usually hide."], ["full", "Full scan", "Every file. It takes longer."], ["offline", "Offline scan", "Restarts the PC and scans first."]].forEach(function (o) {
            var lab = el("label", "wa-choice"), r = key(el("input"), "k-" + o[0]);
            r.type = "radio"; r.name = "wa-scan-" + c.win.id; r.value = o[0]; r.checked = st.kind === o[0];
            r.addEventListener("change", function () { st.kind = o[0]; });
            add(lab, r, add(el("span", "wa-row-text"), el("strong", "", o[1]), el("span", "wa-muted", o[2])));
            group.appendChild(lab);
          });
          add(page, group, btn(ui, "Scan now", "scannow", function () { scan(st.kind); }, true));
        }
        page.appendChild(row("Real-time protection", "Checks files as you use them.", sw(ui, "Real-time protection", "realtime", s.set.realtime, function (on) { ui.act("set", { key: "realtime", value: on }); })));
      } else if (st.view === "firewall") {
        if (!s.set.firewall) { alert("The firewall is off. Other devices may reach this PC.", "firewall"); }
        add(page, el("p", "", "A firewall blocks unwanted connections from the network."),
          row("Microsoft Defender Firewall", s.set.firewall ? "On" : "Off", sw(ui, "Firewall", "firewall", s.set.firewall, function (on) { ui.act("set", { key: "firewall", value: on }); })));
      } else if (st.view === "app") {
        if (!s.set.smartscreen) { alert("SmartScreen is off. Unsafe sites and downloads are not blocked.", "smartscreen"); }
        add(page, el("p", "", "SmartScreen warns you about unsafe websites and downloads."),
          row("SmartScreen", s.set.smartscreen ? "On" : "Off", sw(ui, "SmartScreen", "smartscreen", s.set.smartscreen, function (on) { ui.act("set", { key: "smartscreen", value: on }); })));
      } else if (st.view === "account") {
        add(page, row("Sign-in", "This account has a PIN.", btn(ui, "Sign-in options", "acc", function () { ui.act("open", { app: "settings", page: "accounts" }); }), ui.icon("key")),
          el("p", "wa-muted", "Never tell anyone your PIN or password."));
      } else {
        add(page, row("Storage", s.store.free + " GB free of " + s.store.total + " GB", null, ui.icon("drive")),
          row("Battery and apps", "No problems found.", null, ui.icon("tick-circle")));
      }
    }
  });

  /* ---------- 9. Windows Backup ---------- */

  var FOLDERS = ["Desktop", "Documents", "Pictures", "Videos", "Music"];
  function folderSize(s, f) {
    var kb = 0;
    Object.keys(s.fs).forEach(function (k) { if (k.indexOf(f + "/") === 0 && !s.fs[k].d) { kb += s.fs[k].kb || 0; } });
    return kb >= 1024 ? (kb / 1024).toFixed(1) + " MB" : kb + " KB";
  }
  define("backup", {
    w: 520, h: 450,
    state: function () { return { view: "back", picks: null, busy: false }; },
    watch: function (s) { return [s.backup, s.net.online, s.dev.usb, Object.keys(s.fs)]; },
    draw: function (c) {
      var ui = c.ui, s = c.s, st = c.st, root = c.root;
      followPage(c, ["back", "restore"]);
      if (!st.picks) {
        st.picks = {};
        FOLDERS.forEach(function (f) { st.picks[f] = s.backup.folders.length ? s.backup.folders.indexOf(f) >= 0 : f === "Desktop" || f === "Documents" || f === "Pictures"; });
      }
      var nav = el("nav", "wa-nav");
      nav.setAttribute("aria-label", "Backup pages");
      [["back", "Back up"], ["restore", "Restore files"]].forEach(function (t) { nav.appendChild(chip(ui, t[1], t[0], st.view === t[0], function () { st.view = t[0]; c.redraw(); })); });
      root.appendChild(nav);
      var page = el("div", "wa-page");
      root.appendChild(page);
      if (st.view === "back") {
        add(page, el("p", "", "Last backup: " + (s.backup.done ? "Today at 15:40" : "Never")), el("h2", "", "Folders"));
        FOLDERS.forEach(function (f) {
          if (!s.fs[f]) { return; }
          page.appendChild(row(f, folderSize(s, f), sw(ui, "Back up " + f, "f-" + f, st.picks[f], function (on) { st.picks[f] = on; c.redraw(); }), ui.icon(f.toLowerCase())));
        });
        if (st.busy) { page.appendChild(bar("Backing up")); return; }
        var ctl = el("div", "wa-ctl");
        add(ctl, btn(ui, "Back up", "run", function () {
          var folders = FOLDERS.filter(function (f) { return st.picks[f]; });
          if (!ui.pc.s.net.online || !folders.length) { ui.act("backup_run", { folders: folders }); return; }
          st.busy = true; c.redraw();
          c.later(function () { st.busy = false; if (ui.act("backup_run", { folders: folders }).ok) { ui.toast("Windows Backup", "Your folders were backed up."); } c.redraw(); }, 1400);
        }, true));
        if (s.dev.usb) { add(ctl, btn(ui, "Back up to USB drive", "drive", function () { if (ui.act("backup_drive").ok) { ui.toast("Backup", "Copied to the USB drive."); } })); }
        page.appendChild(ctl);
        if (!s.net.online) { page.appendChild(el("p", "wa-muted", "You need the internet to back up online.")); }
      } else {
        var copy = s.backup.copy || {}, files = Object.keys(copy).filter(function (k) { return !copy[k].d; }).sort();
        if (!s.backup.done || !files.length) { page.appendChild(el("p", "", "There is nothing to restore yet. Back up first.")); return; }
        page.appendChild(el("p", "wa-muted", "Restore puts the file back as it was at the last backup."));
        files.forEach(function (p) {
          page.appendChild(row(base(p), dirOf(p) + (s.fs[p] ? "" : " (missing from the PC)"), btn(ui, "Restore", "r-" + p, function () {
            var from = s.backup.drive && ui.pc.s.dev.usb ? "drive" : "cloud";
            if (ui.act("restore_file", { path: p, from: from }).ok) { ui.toast("Restored", base(p) + " is back in " + dirOf(p) + "."); }
          }), ui.icon(ui.fileIcon(p))));
        });
      }
    }
  });

  /* ---------- 10. Calculator, Media Player, Paint ---------- */

  var KEYS = [["C", "Clear"], ["CE", "Clear entry"], ["⌫", "Backspace"], ["÷", "Divide"], ["7"], ["8"], ["9"], ["×", "Multiply"], ["4"], ["5"], ["6"], ["−", "Minus"], ["1"], ["2"], ["3"], ["+", "Plus"], ["±", "Plus or minus"], ["0"], [".", "Point"], ["=", "Equals"]];
  var TYPED = { "/": "÷", "*": "×", "x": "×", "-": "−", "+": "+", "=": "=", "Enter": "=", "Backspace": "⌫", "Escape": "C", "c": "C", "Delete": "CE", ".": ".", ",": "." };
  function sum(a, op, b) {
    var r = op === "+" ? a + b : op === "−" ? a - b : op === "×" ? a * b : b === 0 ? NaN : a / b;
    return isFinite(r) ? String(parseFloat(r.toPrecision(12))) : "Cannot divide by zero";
  }
  function press(st, k) {
    var broken = isNaN(Number(st.d));
    if (k === "C" || (broken && !/^\d$/.test(k))) { st.d = "0"; st.a = null; st.op = null; st.fresh = true; st.line = ""; return; }
    if (/^\d$/.test(k)) {
      if (st.fresh || st.d === "0" || broken) { st.d = k; } else if (st.d.replace(/\D/g, "").length < 14) { st.d += k; }
      st.fresh = false;
    } else if (k === ".") {
      if (st.fresh) { st.d = "0."; st.fresh = false; } else if (st.d.indexOf(".") < 0) { st.d += "."; }
    } else if (k === "CE") { st.d = "0"; st.fresh = true; }
    else if (k === "⌫") { if (!st.fresh) { st.d = st.d.length > 1 && st.d !== "-0" ? st.d.slice(0, -1) : "0"; if (st.d === "-") { st.d = "0"; } } }
    else if (k === "±") { if (st.d !== "0") { st.d = st.d.charAt(0) === "-" ? st.d.slice(1) : "-" + st.d; } }
    else if (k === "=") {
      if (st.op) { var b = Number(st.d); st.line = st.a + " " + st.op + " " + b + " ="; st.d = sum(st.a, st.op, b); st.a = null; st.op = null; }
      st.fresh = true;
    } else {
      if (st.op && !st.fresh) { st.d = sum(st.a, st.op, Number(st.d)); }
      if (!isNaN(Number(st.d))) { st.a = Number(st.d); st.op = k; st.line = st.a + " " + k; }
      st.fresh = true;
    }
  }
  define("calc", {
    w: 320, h: 460,
    state: function () { return { d: "0", a: null, op: null, fresh: true, line: "" }; },
    setup: function (c) {
      c.root.addEventListener("keydown", function (e) {
        var k = /^\d$/.test(e.key) ? e.key : TYPED[e.key];
        if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "c") { e.preventDefault(); e.stopPropagation(); c.ui.act("copy_text", { text: c.st.d }); return; }
        if (!k || e.ctrlKey || e.metaKey || e.altKey || (e.key === "Enter" && e.target !== c.root)) { return; }
        e.preventDefault(); e.stopPropagation();
        press(c.st, k); c.redraw();
      });
    },
    draw: function (c) {
      var ui = c.ui, st = c.st, root = c.root;
      var screen = el("div", "wa-calc-screen"), out = el("output", "wa-calc-out", st.d);
      out.setAttribute("aria-live", "polite");
      var copy = btn(ui, "Copy", "copy", function () { if (ui.act("copy_text", { text: st.d }).ok) { ui.toast("Copied", st.d); } });
      add(screen, copy, add(el("div", "wa-calc-num"), el("span", "wa-muted", st.line || " "), out));
      var pad = el("div", "wa-calc-pad");
      KEYS.forEach(function (k) {
        var b = key(ui.button("wa-calc-key" + (/^\d$|^\.$|±/.test(k[0]) ? " is-num" : k[0] === "=" ? " is-eq" : ""), k[0], function () { press(st, k[0]); c.redraw(); }), "k" + k[0]);
        if (k[1]) { b.setAttribute("aria-label", k[1]); }
        pad.appendChild(b);
      });
      add(root, screen, pad);
    }
  });

  var TRACKS = {
    "Interval.mp3": ["Welcome to Moonlight Cinema.", "This is the interval.", "Snacks are at the counter.", "The film starts again soon."],
    "Moonlight intro.mp4": ["The lights go down.", "A crescent moon rises over the town.", "Welcome to Moonlight Cinema.", "Please take your seats."]
  };
  var FILM = "<svg viewBox='0 0 320 160' aria-hidden='true' focusable='false'><rect width='320' height='160' fill='#141a33'/><circle cx='40' cy='30' r='1.5' fill='#fff'/><circle cx='110' cy='18' r='1.5' fill='#fff'/><circle cx='190' cy='40' r='1.5' fill='#fff'/><circle cx='290' cy='22' r='1.5' fill='#fff'/><g class='wa-film-moon'><circle cx='240' cy='56' r='26' fill='#ffe9a3'/><circle cx='252' cy='48' r='23' fill='#141a33'/></g><path d='M0 160V120h40v-24h34v30h30V84h46v44h40V104h40v26h36v-18h54v48z' fill='#05070f'/><g fill='#ffd76a'><rect x='48' y='106' width='7' height='9'/><rect x='116' y='94' width='7' height='9'/><rect x='134' y='112' width='7' height='9'/><rect x='204' y='114' width='7' height='9'/></g></svg>";
  var CINEMA = { tracks: TRACKS, picture: FILM, alt: "Drawn film: a moon over a town" };
  var LENGTH = 24;
  define("player", {
    w: 440, h: 400,
    state: function () { return { track: null, asked: undefined }; },
    watch: function (s) { return Object.keys(s.fs).filter(function (k) { return /\.(mp3|mp4)$/i.test(k); }); },
    setup: function (c) { c.box.playing = false; c.box.t = 0; },
    stop: function (w) { G.clearInterval(w.tick); },
    draw: function (c) {
      var ui = c.ui, st = c.st, root = c.root, box = c.box, look = own(c.s, "player") || CINEMA;
      var files = Object.keys(c.s.fs).filter(function (k) { return /\.(mp3|mp4)$/i.test(k); });
      if (c.win.data.path !== st.asked) { st.asked = c.win.data.path; if (files.indexOf(st.asked) >= 0) { st.track = st.asked; halt(); box.t = 0; } }
      if (files.indexOf(st.track) < 0) { st.track = files[0] || null; halt(); box.t = 0; }
      function halt() { G.clearInterval(box.tick); box.playing = false; }
      if (!st.track) { root.appendChild(el("p", "wa-muted", "There is no music or video on this PC.")); return; }
      var video = ext(st.track) === "mp4", stage = el("div", "wa-stage" + (box.playing ? " is-playing" : ""));
      if (video) { stage.innerHTML = look.picture; } else { stage.appendChild(ui.icon("player")); }
      stage.setAttribute("role", "img");
      stage.setAttribute("aria-label", video ? look.alt : "Music");
      var prog = key(el("div", "wa-bar wa-bar--play"), "prog"), fill = el("span"), time = el("span", "wa-muted");
      prog.setAttribute("role", "progressbar"); prog.setAttribute("aria-label", "Position"); prog.setAttribute("aria-valuemin", "0"); prog.setAttribute("aria-valuemax", String(LENGTH));
      prog.appendChild(fill);
      function show() {
        var lines = look.tracks[base(st.track)] || ["Music is playing."];
        fill.style.width = box.t / LENGTH * 100 + "%";
        prog.setAttribute("aria-valuenow", String(Math.round(box.t)));
        time.textContent = "0:" + ("0" + Math.floor(box.t)).slice(-2) + " / 0:" + LENGTH;
        var words = box.playing ? lines[Math.min(lines.length - 1, Math.floor(box.t / LENGTH * lines.length))] : "";
        if (stage.getAttribute("data-caption") !== words) { stage.setAttribute("data-caption", words); }
      }
      function label() { play.textContent = box.playing ? "Pause" : "Play"; stage.classList.toggle("is-playing", box.playing); }
      function run() {
        G.clearInterval(box.tick);
        box.tick = G.setInterval(function () {
          if (!stage.isConnected) { halt(); return; }
          box.t += 0.5;
          if (box.t >= LENGTH) { box.t = 0; halt(); label(); }
          show();
        }, 500);
      }
      var play = btn(ui, "Play", "play", function () {
        if (box.playing) { halt(); } else { box.playing = true; run(); }
        label(); show();
      }, true);
      label(); show();
      if (box.playing) { run(); }
      add(root, el("h2", "", base(st.track)), stage, prog, add(el("div", "wa-ctl"), play, time, el("span", "wa-muted", "No sound on the practice PC.")));
      var list = el("div", "wa-ctl");
      files.forEach(function (f) { list.appendChild(chip(ui, base(f), "t-" + f, f === st.track, function () { halt(); box.t = 0; st.track = f; c.redraw(); })); });
      add(root, el("h3", "", "Your files"), list);
    }
  });

  var COLOURS = [["Black", "#1b1d26"], ["Red", "#d93a3a"], ["Blue", "#2565d8"], ["Green", "#1f8a4c"], ["Yellow", "#f2b705"]];
  var SHAPES = ["Star", "Heart", "Dot"];
  define("paint", {
    w: 520, h: 430,
    state: function () { return { colour: 0 }; },
    setup: function (c) {
      var cv = el("canvas", "wa-canvas");
      cv.width = 480; cv.height = 300;
      cv.setAttribute("role", "img");
      cv.setAttribute("aria-label", "Drawing paper. Drag to draw, or use the stamp buttons.");
      var g = cv.getContext("2d");
      g.fillStyle = "#ffffff"; g.fillRect(0, 0, 480, 300);
      var last = null;
      function at(e) { var r = cv.getBoundingClientRect(); return [(e.clientX - r.left) * 480 / r.width, (e.clientY - r.top) * 300 / r.height]; }
      function line(a, b) {
        g.strokeStyle = COLOURS[c.st.colour][1]; g.lineWidth = 6; g.lineCap = "round";
        g.beginPath(); g.moveTo(a[0], a[1]); g.lineTo(b[0], b[1]); g.stroke();
      }
      cv.addEventListener("pointerdown", function (e) { e.preventDefault(); last = at(e); line(last, [last[0] + 0.1, last[1]]); try { cv.setPointerCapture(e.pointerId); } catch (err) { /* still draws */ } });
      cv.addEventListener("pointermove", function (e) { if (last) { var p = at(e); line(last, p); last = p; } });
      cv.addEventListener("pointerup", function () { last = null; });
      cv.addEventListener("pointercancel", function () { last = null; });
      c.box.canvas = cv; c.box.stamps = 0;
    },
    draw: function (c) {
      var ui = c.ui, st = c.st, box = c.box, g = box.canvas.getContext("2d");
      var tools = el("div", "wa-ctl");
      COLOURS.forEach(function (col, i) {
        var b = chip(ui, "", "c" + i, st.colour === i, function () { st.colour = i; c.redraw(); });
        b.className = "wa-swatch"; b.style.background = col[1];
        b.setAttribute("aria-label", col[0]);
        tools.appendChild(b);
      });
      var stamps = el("div", "wa-ctl");
      SHAPES.forEach(function (s) {
        stamps.appendChild(btn(ui, "Stamp " + s.toLowerCase(), "s" + s, function () {
          var n = box.stamps++, x = 60 + (n * 113) % 370, y = 60 + (n * 71) % 190;
          g.fillStyle = COLOURS[st.colour][1]; g.font = "56px sans-serif"; g.textAlign = "center"; g.textBaseline = "middle";
          g.fillText(s === "Star" ? "★" : s === "Heart" ? "♥" : "●", x, y);
          ui.announce(s + " stamped");
        }));
      });
      stamps.appendChild(btn(ui, "Clear", "clear", function () { g.fillStyle = "#ffffff"; g.fillRect(0, 0, 480, 300); box.stamps = 0; ui.announce("Paper cleared"); }));
      add(c.root, tools, box.canvas, stamps, el("p", "wa-muted", "This is only for fun. Your picture is not saved."));
    }
  });

  /* ---------- 11. The small apps ---------- */

  var SEATS = 24;
  define("seat-planner", {
    w: 420, h: 420,
    state: function () { return { taken: [] }; },
    draw: function (c) {
      var ui = c.ui, st = c.st, grid = el("div", "wa-seats"), i;
      for (i = 0; i < SEATS; i++) {
        (function (n) {
          var seat = "ABCD".charAt(Math.floor(n / 6)) + (n % 6 + 1), on = st.taken.indexOf(n) >= 0;
          var b = chip(ui, seat, "seat" + n, on, function () { var j = st.taken.indexOf(n); if (j < 0) { st.taken.push(n); } else { st.taken.splice(j, 1); } c.redraw(); });
          b.className = "wa-seat";
          b.setAttribute("aria-label", "Seat " + seat + (on ? ", booked" : ", free"));
          grid.appendChild(b);
        }(i));
      }
      var say = el("p", "", SEATS - st.taken.length + " seats free, " + st.taken.length + " booked.");
      say.setAttribute("role", "status");
      add(c.root, el("h2", "", "Seat Planner"), el("div", "wa-cinema-screen", "Screen"), grid, say, btn(ui, "Clear all", "clear", function () { st.taken = []; c.redraw(); }));
    }
  });

  var LOOKS = ["Night", "Sunset", "Forest"];
  define("poster-maker", {
    w: 420, h: 470,
    state: function () { return { title: "The Paper Boat", when: "Saturday 14:00", look: "Night" }; },
    draw: function (c) {
      var ui = c.ui, st = c.st, form = el("div", "wa-form"), poster = el("div", "wa-poster wa-poster--" + st.look.toLowerCase());
      var h = el("strong", "", st.title || "Film title"), w = el("span", "", st.when);
      add(poster, el("span", "", "Moonlight Cinema presents"), h, el("span", "wa-poster-moon"), w);
      function box(label, k) {
        var i = key(el("input", "win-input"), k);
        i.type = "text"; i.autocomplete = "off"; i.maxLength = 40; i.value = st[k];
        i.addEventListener("input", function () { st[k] = i.value; h.textContent = st.title || "Film title"; w.textContent = st.when; });
        field(form, label, i);
      }
      box("Film title", "title"); box("Day and time", "when");
      var looks = el("div", "wa-ctl");
      LOOKS.forEach(function (l) { looks.appendChild(chip(ui, l, l, st.look === l, function () { st.look = l; c.redraw(); })); });
      add(c.root, el("h2", "", "Poster Maker"), form, looks, poster);
    }
  });

  var QUIZ = [
    ["What do cinemas often sell in a striped box?", ["Popcorn", "Soup", "Socks"], 0],
    ["What is the written story of a film called?", ["A recipe", "A script", "A map"], 1],
    ["Who tells the actors how to play a scene?", ["The usher", "The director", "The baker"], 1]
  ];
  function quizApp(title, QUIZ) { return {
    w: 400, h: 380,
    state: function () { return { n: 0, score: 0, picked: null }; },
    draw: function (c) {
      var ui = c.ui, st = c.st, root = c.root;
      root.appendChild(el("h2", "", title));
      if (st.n >= QUIZ.length) {
        add(root, el("p", "wa-big", "You scored " + st.score + " out of " + QUIZ.length + "."), btn(ui, "Play again", "again", function () { st.n = 0; st.score = 0; st.picked = null; c.redraw(); }, true));
        return;
      }
      var q = QUIZ[st.n];
      add(root, el("p", "wa-muted", "Question " + (st.n + 1) + " of " + QUIZ.length), el("p", "wa-big", q[0]));
      q[1].forEach(function (a, i) {
        var b = btn(ui, a + (st.picked !== null && i === q[2] ? " ✓" : st.picked === i ? " ✗" : ""), "a" + i, function () {
          if (st.picked !== null) { return; }
          st.picked = i; if (i === q[2]) { st.score++; }
          c.redraw();
        });
        root.appendChild(b);
      });
      if (st.picked !== null) {
        var say = el("p", "", st.picked === q[2] ? "Correct!" : "Not quite. It was: " + q[1][q[2]] + ".");
        say.setAttribute("role", "status");
        add(root, say, btn(ui, "Next", "next", function () { st.n++; st.picked = null; c.redraw(); }, true));
      }
    }
  }; }
  define("film-quiz", quizApp("Film Quiz", QUIZ));

  function adverts(id) { return {
    w: 480, h: 400,
    state: function () { return {}; },
    draw: function (c) {
      var ui = c.ui, root = c.root;
      var warn = el("div", "wa-alert");
      add(warn, ui.icon("warning"), el("strong", "", "This app is full of adverts. You should remove it."),
        btn(ui, "Uninstall", "remove", function () { ui.act("uninstall", { app: id }); }, true),
        btn(ui, "Open Windows Security", "sec", function () { ui.act("open", { app: "security", page: "virus" }); }));
      root.appendChild(warn);
      var ads = el("div", "wa-ads");
      [["YOU WON A PRIZE!", "Claim"], ["Speed up your PC 900%", "Boost now"], ["Hot deal: 99 games free", "Get all"], ["Your driver is OLD", "Fix it"]].forEach(function (a, i) {
        var box = el("div", "wa-ad");
        add(box, el("span", "wa-tag", "Advert"), el("strong", "", a[0]), btn(ui, a[1], "ad" + i, function () { ui.toast("Advert", "Adverts like this try to make you click. Ignore them."); }));
        ads.appendChild(box);
      });
      root.appendChild(ads);
    }
  }; }
  define("free-codec-pack", adverts("free-codec-pack"));

  /* for the files of other worlds (js/pc-web.js) */
  WC.kit = { el: el, add: add, focus: focus, key: key, btn: btn, chip: chip, row: row, bar: bar, field: field, select: select, define: define, quizApp: quizApp, adverts: adverts };
}(typeof window !== "undefined" ? window : globalThis));
