/* The practice PC of the Windows 11 course (windows-course/ pages): a pretend PC that lives only in the page. No DOM.
   Nothing here can touch the visitor's own computer. js/win-course.js and the app files draw it. The same file runs in node
   (scripts/test_win_run.js, scripts/test_win_course.js).

   Parts of this file:
   1. Catalogues: apps and settings keys
   2. Helpers: text, paths and files
   3. The starting PC (state pc.s)
   4. Actions
   5. The machine: act, on, save, load, start options
   6. Marking a task

   Use: var pc = WinRun.machine(win); pc.act("open", {app: "notepad"}); read pc.s. pc.act returns {ok:true} or {ok:false, message}.
   A failed act changes nothing (only pc.s.tried records it). Every good act is added to pc.s.log as [name, args].

   State not named in the contract:
     s.accounts [{name,kind}] (kind "administrator" | "standard"; Riley is an administrator)   s.focus null | {min}
     s.fundo (steps for file_undo)   s.stick (what is on the USB stick while it is out)   s.tried (failed acts)
     s.net.last (network to rejoin when Wi-Fi comes back)   s.backup.copy {path: node} (what was backed up)   s.reset null | {keep}
     s.specs null | {device, cpu, ram, gpu, disks, system} (win.specs: the parts of the PC, shown in About and Task Manager)
     settings data: {page, search}; bin items: {path, node, kids: {fullOldPath: node}}; a zip file node has zip: {nameInside: node}

   Decisions (small gaps, decided the way a real Windows 11 PC behaves):
   - tab_go, tab_close, desk_go, desk_close, desk_name and the check's "desk" count from 0, like s.desk.
   - rename "to" is a new name (or a full path in the same folder). With file_ext off, a new name keeps the old hidden ending.
   - new_file and note_save_as add ".txt" when the name has no ending. note_save_as over another file needs replace:true.
   - move and copy "to" is a folder. A name already there is refused, except copy in the same folder ("name - Copy").
   - Deleting from the USB stick is for good (no Recycle Bin). delete_forever takes file paths or bin paths (bin:true forces the bin).
   - unzip with no "to" makes a folder named after the zip, next to it. go can look inside a zip and "Home" / "This PC".
   - Closing Notepad drops unsaved text (the screen may ask first). note_save on a new note fails: use note_save_as.
   - clip_use pastes into Notepad when it is the front window (as a click in Win+V does). clip_clear keeps pinned items.
   - print_screen copies a picture of the whole screen to the clipboard (the PrtScn key does this too).
   - desk_new (the Task View button) makes a desktop but stays where you are. Win+Ctrl+D also goes to it.
   - key{combo}: panel shortcuts (win, win+v, win+a, win+n, win+tab, win+z, win+h) change no state: the screen opens the panel
     from on("key"). Shortcuts that do an action log that action and then "key"; on() fires once, with "key".
   - wake asks for the PIN (goes to "lock") unless set.lock_away is "never". restart and shutdown finish updates that wait.
   - mail_link on a scam works (so a task can notice it): the browser gets data.blocked = true when SmartScreen is on.
   - Web installs of free-codec-pack are stopped by SmartScreen. With SmartScreen off it installs and adds a threat.
   - Another world (win.world, js/pc-world.js) can bring its own apps (APPS[id].world), actions and an after(s) step: see WORLDS and extend.
     An app that is not in s.apps does not exist on that PC. APPS[id].bad: an unwanted app (SmartScreen stops it, scans find it).
   - did {any:true} also counts tries that failed (like "typed any" in the Command Prompt course). */
(function (G) {
  "use strict";

  /* ---------- 1. Catalogues ---------- */

  function app(name, o) { var a = { name: name, builtin: false, from: "windows", fixed: false, cpu: 2, mem: 90 }, k; for (k in o) { a[k] = o[k]; } return a; }
  var APPS = {
    explorer: app("File Explorer", { builtin: true, fixed: true }), notepad: app("Notepad", { builtin: true }),
    settings: app("Settings", { builtin: true, fixed: true }), store: app("Microsoft Store", { builtin: true, fixed: true }),
    snip: app("Snipping Tool", { builtin: true }), taskmgr: app("Task Manager", { builtin: true, fixed: true }),
    security: app("Windows Security", { builtin: true, fixed: true }), backup: app("Windows Backup", { builtin: true, fixed: true }),
    mail: app("Mail", { builtin: true, mem: 220 }), browser: app("Browser", { builtin: true, cpu: 6, mem: 480 }),
    photos: app("Photos", { builtin: true, mem: 180 }), calc: app("Calculator", { builtin: true, mem: 40 }),
    player: app("Media Player", { builtin: true, mem: 120 }), bin: app("Recycle Bin", { builtin: true, fixed: true }),
    paint: app("Paint", {}), clock: app("Clock", { builtin: true, mem: 40 }),
    "seat-planner": app("Seat Planner", { from: "store" }), "poster-maker": app("Poster Maker", { from: "store" }),
    "film-quiz": app("Film Quiz", { from: "store" }), "free-codec-pack": app("Free Codec Pack", { from: "web", bad: /codec/i })
  };

  function B(def, page) { return { type: "bool", def: def, page: page }; }
  function N(def, min, max, page) { return { type: "num", def: def, min: min, max: max, page: page }; }
  function E(def, values, page) { return { type: "enum", def: def, values: values, page: page }; }
  var PICS = ["moon", "popcorn", "stars", "plain", "photo"];
  var KEYS = {
    wifi: B(true, "network"), airplane: B(false, "network"), bluetooth: B(true, "bluetooth"), night_light: B(false, "system"),
    energy_saver: B(false, "system"), hotspot: B(false, "network"), volume: N(50, 0, 100, "system"), brightness: N(70, 0, 100, "system"),
    mute: B(false, "system"), scale: E(100, [100, 125, 150, 175], "system"),
    resolution: E("1920x1080", ["1920x1080", "1600x900", "1366x768", "1280x720"], "system"),
    theme: E("light", ["light", "dark"], "personalisation"), accent: E("blue", ["blue", "teal", "purple", "orange", "green", "pink"], "personalisation"),
    background: E("moon", PICS, "personalisation"), lock_picture: E("stars", PICS, "personalisation"),
    taskbar_align: E("center", ["center", "left"], "personalisation"), taskbar_side: E("bottom", ["bottom", "top", "left", "right"], "personalisation"),
    taskbar_small: B(false, "personalisation"), taskbar_hide: B(false, "personalisation"), start_size: E("auto", ["auto", "small", "large"], "personalisation"),
    start_pinned: B(true, "personalisation"), start_recent: B(true, "personalisation"), start_all: B(true, "personalisation"),
    dnd: B(false, "system"), notify: B(true, "system"), clip_history: B(false, "system"),
    text_size: N(100, 100, 225, "accessibility"), magnifier: B(false, "accessibility"), zoom: N(200, 100, 400, "accessibility"),
    narrator: B(false, "accessibility"), captions: B(false, "accessibility"), mono: B(false, "accessibility"),
    contrast: E("none", ["none", "night", "desert"], "accessibility"), colour_filter: E("none", ["none", "grey", "redgreen"], "accessibility"),
    pointer_size: N(1, 1, 15, "accessibility"), pointer_speed: N(10, 1, 20, "bluetooth"), mouse_main: E("left", ["left", "right"], "bluetooth"),
    sticky: B(false, "accessibility"), onscreen_keyboard: B(false, "accessibility"),
    language: E("English (United Kingdom)", ["English (United Kingdom)", "English (United States)", "French", "Spanish", "Arabic"], "time"),
    time_auto: B(true, "time"), screen_off: N(10, 0, 300, "system"), sleep_after: N(30, 0, 300, "system"),
    display_mode: E("pc", ["pc", "duplicate", "extend", "second"], "system"), storage_sense: B(false, "system"),
    firewall: B(true, "privacy"), realtime: B(true, "privacy"), smartscreen: B(true, "privacy"),
    update_hours: E("auto", ["auto", "manual"], "update"), file_ext: B(false, "explorer"), snap: B(true, "system"),
    lock_away: E("every", ["every", "never"], "accounts"), spell: B(true, "time")
  };
  var DEFAULTS = { txt: "notepad", jpg: "photos", png: "photos", mp3: "player", mp4: "player", pdf: "browser" };
  (function () { var e; for (e in DEFAULTS) { KEYS["default_" + e] = { type: "app", def: DEFAULTS[e], page: "apps" }; } Object.keys(APPS).forEach(function (id) { KEYS["notify_" + id] = B(true, "system"); }); }());

  /* ---------- 2. Helpers ---------- */

  var NOW = "2026-10-12 15:40";
  var ROOTS = ["Desktop", "Documents", "Downloads", "Pictures", "Music", "Videos", "OneDrive"];
  var BAD = /[\\\/:*?"<>|]/;
  function Fail(message) { this.message = message; }
  function no(message) { throw new Fail(message); }
  function copyOf(x) { return x === undefined ? undefined : JSON.parse(JSON.stringify(x)); }
  function has(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }
  function norm(t) { return String(t).toLowerCase().replace(/\s+/g, " ").trim(); }
  function same(a, b) { return String(a).toLowerCase() === String(b).toLowerCase(); }
  function list(x) { return x === undefined || x === null ? [] : [].concat(x); }
  function parts(p) { return String(p === undefined || p === null ? "" : p).split("/").map(function (x) { return x.trim(); }).filter(Boolean); }
  function clean(p) { return parts(p).join("/"); }
  function base(p) { var a = parts(p); return a[a.length - 1] || ""; }
  function dirOf(p) { var a = parts(p); a.pop(); return a.join("/"); }
  function join(d, n) { return d ? d + "/" + n : n; }
  function extOf(n) { var i = n.lastIndexOf("."); return i > 0 ? n.slice(i) : ""; }
  function stem(n) { return n.slice(0, n.length - extOf(n).length); }
  function inside(p, dir) { return p.toLowerCase().indexOf(dir.toLowerCase() + "/") === 0; }
  function under(p, dir) { return same(p, dir) || inside(p, dir); }
  function isRoot(p) { return parts(p).length === 1 && ROOTS.concat("USB").some(function (r) { return same(r, p); }); }
  function inOD(p) { return under(p, "OneDrive") && !same(p, "OneDrive"); }
  function sizeOf(t) { return Math.max(1, Math.ceil(String(t).length / 1024)); }
  function findKey(map, p) { var w = clean(p).toLowerCase(), k; for (k in map) { if (has(map, k) && k.toLowerCase() === w) { return k; } } return null; }
  function find(s, p) { return findKey(s.fs, p); }
  function need(s, p) { var k = find(s, p); if (!k) { no("\"" + (base(p) || "That") + "\" is not there. Check the name and the folder."); } return k; }
  function needDir(s, p) { var k = find(s, p); if (!k || !s.fs[k].d) { no("There is no folder called \"" + (base(p) || "that") + "\". Choose a folder that exists."); } return k; }
  function goodName(n) {
    n = String(n === undefined || n === null ? "" : n).trim().replace(/\.+$/, "").trim();
    if (!n) { no("Type a name first."); }
    if (BAD.test(n)) { no("A file name cannot contain any of these: \\ / : * ? \" < > |"); }
    if (/^(con|prn|aux|nul|com\d|lpt\d)(\.|$)/i.test(n)) { no("Windows keeps that name for itself. Choose another name."); }
    return n;
  }
  function kidsOf(s, dir) { return Object.keys(s.fs).filter(function (k) { return inside(k, dir); }); }
  function childrenOf(s, dir) { return kidsOf(s, dir).filter(function (k) { return same(dirOf(k), dir); }); }
  function notRoot(p) { if (isRoot(p)) { no("Windows needs the " + p + " folder. You cannot change it."); } }
  function place(s, path, node) {
    if (node.date === undefined) { node.date = NOW; }
    if (node.kb === undefined) { node.kb = node.d ? 0 : sizeOf(node.t || ""); }
    if (inOD(path)) { if (!node.od) { node.od = "local"; } } else { delete node.od; }
    s.fs[path] = node;
  }
  function remove(s, k) { kidsOf(s, k).forEach(function (c) { delete s.fs[c]; }); delete s.fs[k]; }
  function relocate(s, from, to) {
    var all = [from].concat(kidsOf(s, from)), nodes = all.map(function (k) { var n = s.fs[k]; delete s.fs[k]; return n; });
    all.forEach(function (k, i) { place(s, to + k.slice(from.length), nodes[i]); });
    s.wins.forEach(function (w) {
      if (w.data.path && under(w.data.path, from)) { w.data.path = to + w.data.path.slice(from.length); }
      if (w.data.tabs) { w.data.tabs = w.data.tabs.map(function (t) { return under(t, from) ? to + t.slice(from.length) : t; }); }
    });
  }
  function duplicate(s, from, to) {
    var all = [from].concat(kidsOf(s, from)).map(function (k) { return [to + k.slice(from.length), copyOf(s.fs[k])]; });
    all.forEach(function (x) { place(s, x[0], x[1]); });
  }
  function freeName(s, dir, name, tag) {
    var e = extOf(name), b = stem(name), n = b + tag + e, i = 2;
    while (find(s, join(dir, n))) { n = b + tag + " (" + i + ")" + e; i++; }
    return join(dir, n);
  }
  function pathList(s, a) {
    var p = list(a.paths !== undefined ? a.paths : a.path);
    if (!p.length) { no("Select a file or folder first."); }
    return p;
  }
  function undoable(s, u) { s.fundo.push(u); if (s.fundo.length > 30) { s.fundo.shift(); } }

  /* ---------- 3. The starting PC ---------- */

  function baseFs() {
    var fs = {};
    function dir(p) { fs[p] = { d: true, kb: 0, date: "2026-10-01 09:00" }; if (inOD(p)) { fs[p].od = "local"; } }
    function txt(p, t, date) { fs[p] = { t: t, kb: sizeOf(t), date: date || "2026-10-09 14:05" }; if (inOD(p)) { fs[p].od = "local"; } }
    function other(p, kb, date) { fs[p] = { kb: kb, date: date || "2026-10-05 11:30" }; }
    ROOTS.concat("Documents/Letters", "Documents/Posters").forEach(dir);
    txt("Desktop/Welcome.txt", "Welcome to Moonlight Cinema, Riley!\nThis is your practice PC.\nAsk Noor if you get stuck.\n", "2026-10-12 09:00");
    txt("Documents/Rota.txt", "Rota for this week\nMonday: Riley and Omar\nFriday: Noor and Riley\nSaturday: Omar\n");
    txt("Documents/Snack list.txt", "Snacks to order\nPopcorn kernels\nLemonade\nChocolate buttons\n", "2026-10-08 16:20");
    txt("Documents/Letters/Thank you.txt", "Dear Mr Lee,\nThank you for fixing the foyer lights.\nFrom everyone at Moonlight Cinema\n", "2026-10-02 10:15");
    txt("Documents/Posters/Summer poster.txt", "Summer films at Moonlight\nEvery Saturday at 2 pm\n", "2026-07-03 12:00");
    txt("Documents/Posters/Old poster.txt", "Spring films\nThis poster is out of date.\n", "2026-03-10 12:00");
    txt("Downloads/film-times.txt", "Film times\n14:00 The Paper Boat\n17:00 Night Train\n20:00 Star Harbour\n", "2026-10-12 08:30");
    other("Downloads/trailer.mp4", 48200);
    other("Downloads/IMG_2041.jpg", 3100, "2026-10-10 17:45");
    other("Downloads/setup-old.exe", 15400, "2026-02-18 13:10");
    fs["Downloads/tickets.zip"] = { kb: 2, date: "2026-10-07 09:40", zip: { "adult.txt": { t: "Adult ticket: 8 pounds\n", kb: 1, date: "2026-10-07 09:40" }, "child.txt": { t: "Child ticket: 5 pounds\n", kb: 1, date: "2026-10-07 09:40" } } };
    other("Pictures/Foyer.jpg", 2400);
    other("Pictures/Screen 1.jpg", 2900, "2026-09-28 18:00");
    other("Pictures/Popcorn.jpg", 1800, "2026-09-14 15:30");
    other("Music/Interval.mp3", 4200);
    other("Videos/Moonlight intro.mp4", 26500);
    txt("OneDrive/Shared rota.txt", "Shared rota\nNoor: Monday to Friday\nOmar: weekends\n");
    txt("OneDrive/Prices.txt", "Prices\nSmall popcorn: 3 pounds\nLarge popcorn: 5 pounds\n", "2026-10-06 10:00");
    fs["OneDrive/Prices.txt"].od = "online";
    return fs;
  }

  function baseRun() {
    function r(name, cpu, mem) { return { name: name, app: null, cpu: cpu, mem: mem, stuck: false }; }
    return [r("System", 1, 900), r("Antimalware Service", 2, 260), r("OneDrive", 1, 140)];
  }

  function baseState() {
    var apps = {}, set = {};
    Object.keys(APPS).filter(function (id) { return !APPS[id].world; }).forEach(function (id) { apps[id] = { on: !!APPS[id].builtin, update: id === "photos" || id === "notepad", startup: id === "mail" || id === "player" }; });
    Object.keys(KEYS).forEach(function (k) { set[k] = KEYS[k].def; });
    return {
      power: "on", user: "Riley", pin: "2580", fs: baseFs(), bin: [], wins: [], desks: ["Desktop 1"], desk: 0, set: set,
      clip: { now: null, items: [] }, apps: apps,
      taskbar: ["explorer", "browser", "store", "mail"], start: ["explorer", "browser", "mail", "store", "photos", "settings", "notepad", "calc", "clock", "snip"],
      notes: [{ id: 1, app: "mail", title: "Noor", text: "Please check the rota today." }, { id: 2, app: "store", title: "Updates ready", text: "Some apps have updates." }],
      run: baseRun(),
      dev: {
        printers: [{ name: "Box office printer", def: true }],
        found: { printers: ["Office printer"], bt: ["Riley's headphones", "Foyer speaker"], wifi: [{ name: "Moonlight-Staff", secure: true, pass: "popcorn2026" }, { name: "Moonlight-Guest", secure: false }, { name: "Cafe-Free", secure: false }] },
        bt: [], queue: [], usb: false, screen2: false
      },
      net: { wifi: "Moonlight-Staff", router: "ok", online: true, last: "Moonlight-Staff" },
      upd: { list: [{ name: "Security update, October 2026", state: "ready" }, { name: "Virus protection update", state: "ready" }], checked: false, paused: 0 },
      sec: { threats: [], scans: [], quarantined: [] },
      perm: { camera: { on: true, apps: { browser: true, photos: true } }, microphone: { on: true, apps: { browser: true, snip: true } }, location: { on: true, apps: { browser: true } } },
      backup: { folders: [], on: false, done: false, drive: false, copy: {} }, points: [], store: { free: 12, total: 256, temp: { downloads: 4, recycle: 2, temp: 3, thumbs: 1 } },
      mail: [
        { id: "m1", from: "Noor", addr: "noor@moonlight.example", subject: "Rota for Friday", body: "Can you work on Friday evening? Thanks, Noor", link: "", scam: false, state: "in" },
        { id: "m2", from: "Omar", addr: "omar@moonlight.example", subject: "Snack order", body: "We are low on lemonade. Please add it to the list.", link: "", scam: false, state: "in" },
        { id: "m3", from: "Moonlight News", addr: "news@moonlight.example", subject: "This week's films", body: "See what is showing this week.", link: "https://moonlight.example/films", scam: false, state: "in" },
        { id: "m4", from: "Moonlight Pay Office", addr: "pay@m00nlight-pay.example.net", subject: "URGENT: your pay is on hold", body: "Click the link in 1 hour or you will not be paid. Type your password to fix it.", link: "http://m00nlight-pay.example.net/login", scam: true, state: "in" }
      ],
      shots: null, prints: [], log: [], accounts: [{ name: "Riley", kind: "administrator" }, { name: "Noor", kind: "administrator" }],
      focus: null, fundo: [], stick: {}, tried: [], reset: null, nid: 10
    };
  }

  function online(s) { s.net.online = !!(s.net.wifi && s.net.router === "ok" && s.set.wifi && !s.set.airplane); return s.net.online; }
  function needNet(s) { if (!online(s)) { no("There is no internet. Connect to Wi-Fi first."); } }
  function nextId(s) { s.nid += 1; return s.nid; }
  function note(s, appId, title, text) { s.notes.push({ id: nextId(s), app: appId, title: title, text: text }); }

  /* ---------- 4. Actions ---------- */

  function appId(s, id) { if (!has(APPS, id) || !has(s.apps, id)) { no("There is no app called \"" + id + "\" on this PC."); } return id; }
  function installed(s, id) { appId(s, id); if (!s.apps[id].on) { no(APPS[id].name + " is not on this PC. Get it from the Microsoft Store first."); } return id; }
  function onDesk(s) { return s.wins.filter(function (w) { return w.desk === s.desk; }); }
  function frontWin(s) { var a = onDesk(s).filter(function (w) { return w.state !== "min"; }); return a[a.length - 1] || null; }
  function winOf(s, a) {
    var w = null, i;
    for (i = s.wins.length - 1; i >= 0 && !w; i--) {
      if (a.id !== undefined && a.id !== null) { if (String(s.wins[i].id) === String(a.id)) { w = s.wins[i]; } }
      else if (a.app && s.wins[i].app === a.app && s.wins[i].desk === s.desk) { w = s.wins[i]; }
    }
    if (!w && (a.id === undefined || a.id === null) && a.app) { for (i = s.wins.length - 1; i >= 0 && !w; i--) { if (s.wins[i].app === a.app) { w = s.wins[i]; } } }
    if (!w && a.id === undefined && !a.app) { w = frontWin(s); }
    if (!w) { no((a.app && APPS[a.app] ? APPS[a.app].name : "That window") + " is not open. Open it first."); }
    return w;
  }
  function raise(s, w) { s.wins.splice(s.wins.indexOf(w), 1); s.wins.push(w); }
  function sink(s, w) { s.wins.splice(s.wins.indexOf(w), 1); s.wins.unshift(w); }
  function minimise(s, w) { if (w.state !== "min") { w.prev = w.state; w.state = "min"; } sink(s, w); }
  function unmin(w) { if (w.state === "min") { w.state = w.prev || "normal"; delete w.prev; } }
  var SNAPS = { left: [0, 0, 50, 100], right: [50, 0, 50, 100], tl: [0, 0, 50, 50], tr: [50, 0, 50, 50], bl: [0, 50, 50, 50], br: [50, 50, 50, 50] };
  function snapTo(s, w, to) {
    if (!to || to === "none") { w.snap = null; w.x = 12; w.y = 8; w.w = 70; w.h = 75; w.state = "normal"; return; }
    if (!has(SNAPS, to)) { no("A window can snap left, right or into a corner."); }
    if (!s.set.snap) { no("Snap is turned off. Turn it on in Settings, System, Multitasking."); }
    w.snap = to; w.state = "normal"; w.x = SNAPS[to][0]; w.y = SNAPS[to][1]; w.w = SNAPS[to][2]; w.h = SNAPS[to][3];
  }
  function addRun(s, id) { if (!s.run.some(function (r) { return r.app === id; })) { s.run.push({ name: APPS[id].name, app: id, cpu: APPS[id].cpu, mem: APPS[id].mem, stuck: false }); } }
  function stuck(s, id) { return s.run.some(function (r) { return r.app === id && r.stuck; }); }
  function alive(s, w) { if (stuck(s, w.app)) { no(APPS[w.app].name + " is not responding. End it in Task Manager."); } return w; }
  function dropWin(s, w) {
    s.wins.splice(s.wins.indexOf(w), 1);
    if (!s.wins.some(function (x) { return x.app === w.app; })) { s.run = s.run.filter(function (r) { return r.app !== w.app; }); }
  }

  function openFile(s, path) {
    var k = need(s, path), n = s.fs[k];
    if (n.od === "online") { if (!online(s)) { no("This file is only online. Connect to the internet to open it."); } n.od = "local"; }
    return k;
  }
  function textFile(s, path) {
    var k = openFile(s, path);
    if (s.fs[k].t === undefined) { no("Notepad can only open text files."); }
    return k;
  }
  function fillNote(w, path, text) { w.data = { path: path, text: text, saved: text, undo: [], redo: [] }; }
  function viewPath(s, p) {
    var t = clean(p || "Home"), k;
    if (same(t, "Home")) { return "Home"; }
    if (same(t, "This PC")) { return "This PC"; }
    k = find(s, t);
    if (k && (s.fs[k].d || s.fs[k].zip)) { return k; }
    return needDir(s, t);
  }

  function openWin(s, a) {
    var id = installed(s, a.app), w = null, path = a.path, k;
    if (id === "explorer") { path = viewPath(s, path); }
    else if (id === "notepad") {
      if (path) { k = textFile(s, path); w = s.wins.filter(function (x) { return x.app === id && x.data.path && same(x.data.path, k); })[0] || null; path = k; }
    } else {
      if (path && id !== "browser") { path = openFile(s, path); }
      w = s.wins.filter(function (x) { return x.app === id; })[0] || null;
    }
    if (w) {
      s.desk = w.desk; unmin(w); raise(s, w);
    } else {
      var n = onDesk(s).length % 6;
      w = { id: nextId(s), app: id, state: "normal", snap: null, x: 10 + 3 * n, y: 6 + 3 * n, w: 70, h: 75, desk: s.desk, data: {} };
      if (id === "explorer") { w.data = { tabs: [path], tab: 0, view: "details", sort: "name", desc: false, group: "none", search: "" }; }
      if (id === "notepad") { fillNote(w, path || null, path ? s.fs[path].t : ""); }
      s.wins.push(w);
    }
    if (id !== "explorer" && id !== "notepad") {
      if (path) { if (id === "browser") { w.data.page = a.path; } else { w.data.path = path; } }
      if (a.page !== undefined) { w.data.page = a.page; }
    }
    addRun(s, id);
  }

  function explorerWin(s) {
    var i;
    for (i = s.wins.length - 1; i >= 0; i--) { if (s.wins[i].app === "explorer" && s.wins[i].desk === s.desk) { alive(s, s.wins[i]); return s.wins[i]; } }
    openWin(s, { app: "explorer" });
    return s.wins[s.wins.length - 1];
  }
  function noteWin(s, a) {
    var w = null, i;
    for (i = s.wins.length - 1; i >= 0 && !w; i--) {
      if (s.wins[i].app === "notepad" && (a.id === undefined || a.id === null ? s.wins[i].desk === s.desk : String(s.wins[i].id) === String(a.id))) { w = s.wins[i]; }
    }
    if (!w) { no("Open Notepad first."); }
    return alive(s, w);
  }
  function setText(w, text) {
    if (text === w.data.text) { return; }
    w.data.undo.push(w.data.text); if (w.data.undo.length > 100) { w.data.undo.shift(); }
    w.data.redo = []; w.data.text = text;
  }
  function saveTo(s, w, path) { place(s, path, { t: w.data.text }); w.data.path = path; w.data.saved = w.data.text; }

  function addClip(s, text) {
    s.clip.now = { text: text };
    if (!s.set.clip_history) { return; }
    var pinned = s.clip.items.filter(function (i) { return i.text === text && i.pin; })[0];
    if (pinned) { return; }
    s.clip.items = s.clip.items.filter(function (i) { return i.text !== text; });
    s.clip.items.unshift({ id: nextId(s), text: text, pin: false });
    var free = 0;
    s.clip.items = s.clip.items.filter(function (i) { if (!i.pin) { free++; } return i.pin || free <= 25; });
  }
  function clipItem(s, id) { var it = s.clip.items.filter(function (i) { return String(i.id) === String(id); })[0]; if (!it) { no("That item is not in your clipboard history."); } return it; }
  function needHistory(s) { if (!s.set.clip_history) { no("Clipboard history is off. Turn it on in Settings, System, Clipboard."); } }

  function moveAll(s, paths, to) {
    var dest = needDir(s, to), pairs = [];
    paths.forEach(function (p) {
      var k = need(s, p), target = join(dest, base(k));
      notRoot(k);
      if (under(dest, k)) { no("You cannot put a folder inside itself."); }
      if (same(dirOf(k), dest)) { return; }
      if (find(s, target)) { no("There is already something called \"" + base(k) + "\" there. Rename one of them first."); }
      relocate(s, k, target); pairs.push([k, target]);
    });
    if (pairs.length) { undoable(s, { type: "move", pairs: pairs }); }
  }
  function copyAll(s, paths, to) {
    var dest = needDir(s, to), made = [];
    paths.forEach(function (p) {
      var k = need(s, p), target = join(dest, base(k));
      if (under(dest, k)) { no("You cannot put a folder inside itself."); }
      if (same(dirOf(k), dest)) { target = freeName(s, dest, base(k), " - Copy"); }
      else if (find(s, target)) { no("There is already something called \"" + base(k) + "\" there. Rename one of them first."); }
      duplicate(s, k, target); made.push(target);
    });
    undoable(s, { type: "copy", made: made });
  }
  function toBin(s, k) {
    var kids = {};
    kidsOf(s, k).forEach(function (c) { kids[c] = s.fs[c]; });
    s.bin.push({ path: k, node: s.fs[k], kids: kids });
    remove(s, k);
  }
  function binIndex(s, p) { var i; for (i = s.bin.length - 1; i >= 0; i--) { if (same(s.bin[i].path, clean(p))) { return i; } } return -1; }
  function restore(s, p) {
    var i = binIndex(s, p), it, parent, path = "";
    if (i < 0) { no("That is not in the Recycle Bin."); }
    it = s.bin[i];
    if (find(s, it.path)) { no("There is already something called \"" + base(it.path) + "\" there. Rename it first."); }
    parent = parts(dirOf(it.path));
    parent.forEach(function (n) { path = join(path, n); if (!find(s, path)) { place(s, path, { d: true }); } });
    s.fs[it.path] = it.node;
    Object.keys(it.kids).forEach(function (c) { s.fs[c] = it.kids[c]; });
    s.bin.splice(i, 1);
    return it.path;
  }
  function usbOut(s, safe) {
    if (!s.dev.usb) { no("There is no USB stick in the PC."); }
    var dirty = s.wins.filter(function (w) { return w.app === "notepad" && w.data.path && under(w.data.path, "USB") && w.data.text !== w.data.saved; });
    if (safe && dirty.length) { no("A file on the USB stick is not saved. Save it, then eject."); }
    s.stick = {};
    Object.keys(s.fs).filter(function (k) { return under(k, "USB"); }).forEach(function (k) { s.stick[k] = s.fs[k]; delete s.fs[k]; });
    s.dev.usb = false;
    s.wins.forEach(function (w) { if (w.data.tabs) { w.data.tabs = w.data.tabs.map(function (t) { return under(t, "USB") ? "Home" : t; }); } });
    if (!safe && dirty.length) { dirty.forEach(function (w) { w.data.path = null; w.data.saved = ""; }); note(s, "explorer", "USB stick removed", "Some work was not saved. Use Eject next time."); }
  }
  function usbIn(s) {
    if (s.dev.usb) { no("The USB stick is already in."); }
    s.dev.usb = true;
    s.fs.USB = { d: true, kb: 0, date: NOW };
    Object.keys(s.stick).forEach(function (k) { s.fs[k] = s.stick[k]; });
  }

  function endApps(s) { s.wins = []; s.run = baseRun(); s.clip = { now: null, items: s.clip.items.filter(function (i) { return i.pin; }) }; s.focus = null; s.fundo = []; }
  function finishUpdates(s) { s.upd.list.forEach(function (u) { if (u.state === "restart") { u.state = "installed"; } }); }
  function restartPc(s) { endApps(s); finishUpdates(s); s.desk = 0; s.power = "lock"; }

  function joinWifi(s, name) { s.net.wifi = name; s.net.last = name; }
  function setValue(s, key, value) {
    var d = has(KEYS, key) ? KEYS[key] : null;
    if (!d) { no("There is no setting called \"" + key + "\"."); }
    if (d.type === "bool") {
      if (value !== true && value !== false) { no("That setting can only be on or off."); }
    } else if (d.type === "num") {
      value = Number(value);
      if (!isFinite(value) || value < d.min || value > d.max) { no("Choose a number from " + d.min + " to " + d.max + "."); }
      value = Math.round(value);
    } else if (d.type === "enum") {
      var hit = d.values.filter(function (v) { return same(v, value); });
      if (!hit.length) { no("Choose one of these: " + d.values.join(", ") + "."); }
      value = hit[0];
    } else { installed(s, value); }
    if (key === "display_mode" && value !== "pc" && !s.dev.screen2) { no("No second screen was found. Plug one in first."); }
    if (key === "hotspot" && value) { needNet(s); }
    if (key === "bluetooth" && value && s.set.airplane) { s.set.airplane = false; }
    if (key === "wifi" && value) { s.set.airplane = false; }
    s.set[key] = value;
    if (key === "airplane" && value) { s.set.wifi = false; s.set.bluetooth = false; s.set.hotspot = false; s.net.wifi = null; }
    if (key === "airplane" && !value) { s.set.wifi = true; s.set.bluetooth = true; if (s.net.last) { s.net.wifi = s.net.last; } }
    if (key === "wifi") { s.net.wifi = value ? s.net.last || null : null; if (!value) { s.set.hotspot = false; } }
    if (key === "bluetooth") { s.dev.bt.forEach(function (b) { b.on = value; }); }
    if (key === "volume" && value > 0) { s.set.mute = false; }
    if (key === "clip_history" && !value) { s.clip.items = []; }
  }

  function threat(s, name, file) { if (!s.sec.threats.some(function (t) { return t.name === name; })) { s.sec.threats.push({ name: name, file: file }); } }
  function badApp(s, id) { threat(s, "Unwanted app: " + APPS[id].name, "Downloads/" + id + ".exe"); }
  function account(s, name) { var a = s.accounts.filter(function (x) { return same(x.name, name); })[0]; if (!a) { no("There is no account with that name."); } return a; }
  function kindOf(k) { if (k !== "administrator" && k !== "standard") { no("Choose Administrator or Standard User."); } return k; }
  function keepAdmin(s, a) { if (a.kind === "administrator" && s.accounts.filter(function (x) { return x.kind === "administrator"; }).length < 2) { no("The PC needs at least one administrator."); } }
  function printer(s, name) { var p = s.dev.printers.filter(function (x) { return same(x.name, name); })[0]; if (!p) { no("That printer has not been added yet."); } return p; }
  function job(s, id) { var j = s.dev.queue.filter(function (x) { return String(x.id) === String(id); })[0]; if (!j) { no("That job is not in the print queue."); } return j; }
  function found(listOf, name) { return (listOf || []).map(function (x) { return typeof x === "string" ? x : x.name; }).filter(function (n) { return same(n, name); })[0]; }
  function address(u) { return String(u || "").trim().toLowerCase().replace(/^[a-z]+:\/\//, "").replace(/^www\./, "").replace(/\/+$/, ""); }   // a web address without its trimmings
  function mailOf(s, id) { var m = s.mail.filter(function (x) { return String(x.id) === String(id); })[0]; if (!m || m.state !== "in") { no("That email is not in your inbox."); } return m; }
  function deskNum(s, n) { n = Number(n); if (!(n >= 0 && n < s.desks.length && n === Math.floor(n))) { no("That desktop does not exist."); } return n; }
  function snapshotFiles(s, folders) {
    var copy = {};
    folders.forEach(function (f) { var k = find(s, f); if (k) { [k].concat(kidsOf(s, k)).forEach(function (c) { copy[c] = copyOf(s.fs[c]); }); } });
    return copy;
  }

  var ACT = {
    power_on: function (s) { if (s.power !== "off") { no("The PC is already on."); } s.power = "lock"; },
    unlock: function (s) { if (s.power !== "lock") { no("The lock screen is not showing."); } s.power = "signin"; },
    signin: function (s, a) {
      if (s.power !== "signin" && s.power !== "lock") { no(s.power === "on" ? "You are already signed in." : "Wake or turn on the PC first."); }
      if (String(a.pin) !== String(s.pin)) { no("That PIN is not right. Try again."); }
      s.power = "on";
    },
    lock: function (s) { if (s.power !== "on") { no("You are not signed in."); } s.power = "lock"; },
    sleep: function (s) { if (s.power === "off" || s.power === "sleep") { no("The PC cannot sleep now."); } s.was = s.power; s.power = "sleep"; },
    wake: function (s) { if (s.power !== "sleep") { no("The PC is not asleep."); } s.power = s.set.lock_away === "never" ? s.was || "on" : "lock"; delete s.was; },
    restart: function (s) { if (s.power === "off" || s.power === "sleep") { no("Turn on or wake the PC first."); } restartPc(s); },
    shutdown: function (s) { if (s.power === "off") { no("The PC is already off."); } endApps(s); finishUpdates(s); s.desk = 0; s.power = "off"; },

    open: function (s, a) { openWin(s, a); },
    close: function (s, a) { dropWin(s, alive(s, winOf(s, a))); },
    front: function (s, a) { var w = winOf(s, a); s.desk = w.desk; unmin(w); raise(s, w); },
    min: function (s, a) { var w = winOf(s, a); if (w.state === "min") { no("That window is already minimised."); } minimise(s, w); },
    max: function (s, a) { var w = winOf(s, a); s.desk = w.desk; delete w.prev; w.state = "max"; w.snap = null; raise(s, w); },
    restore: function (s, a) {
      var w = winOf(s, a);
      s.desk = w.desk;
      if (w.state === "min") { unmin(w); } else if (w.state === "max") { w.state = "normal"; } else if (w.snap) { snapTo(s, w, null); }
      raise(s, w);
    },
    place: function (s, a) {
      var w = winOf(s, a);
      function pc(v, old, min) { if (v === undefined) { return old; } v = Number(v); if (!isFinite(v)) { no("That is not a place on the screen."); } return Math.max(min, Math.min(100, v)); }
      w.w = pc(a.w, w.w, 15); w.h = pc(a.h, w.h, 15); w.x = pc(a.x, w.x, -50); w.y = pc(a.y, w.y, 0); w.state = "normal"; w.snap = null; raise(s, w);
    },
    snap: function (s, a) {
      var w = winOf(s, a);
      s.desk = w.desk;
      if (a.to === "max") { w.state = "max"; w.snap = null; delete w.prev; } else { delete w.prev; snapTo(s, w, a.to); }
      raise(s, w);
    },
    show_desktop: function (s) {
      var open = onDesk(s).filter(function (w) { return w.state !== "min"; });
      if (open.length) { s.shown = open.map(function (w) { return w.id; }); open.slice().reverse().forEach(function (w) { minimise(s, w); }); return; }
      list(s.shown).forEach(function (id) { s.wins.forEach(function (w) { if (w.id === id) { unmin(w); raise(s, w); } }); });
      s.shown = [];
    },
    desk_new: function (s) { if (s.desks.length >= 8) { no("That is enough desktops. Close one first."); } var n = 1; while (s.desks.indexOf("Desktop " + n) >= 0) { n++; } s.desks.push("Desktop " + n); },
    desk_go: function (s, a) { s.desk = deskNum(s, a.n); },
    desk_close: function (s, a) {
      var n = deskNum(s, a.n);
      if (s.desks.length < 2) { no("You cannot close your only desktop."); }
      s.desks.splice(n, 1);
      s.wins.forEach(function (w) { if (w.desk === n) { w.desk = Math.max(0, n - 1); } else if (w.desk > n) { w.desk--; } });
      if (s.desk > n || (s.desk === n && n > 0)) { s.desk--; }
    },
    desk_name: function (s, a) { var n = deskNum(s, a.n), name = String(a.name || "").trim(); if (!name) { no("Type a name for the desktop."); } s.desks[n] = name; },
    desk_move: function (s, a) { var w = winOf(s, a), n = deskNum(s, a.n); if (w.desk === n) { no("The window is already on that desktop."); } w.desk = n; raise(s, w); },
    "switch": function (s, a) { var w = winOf(s, a); s.desk = w.desk; unmin(w); raise(s, w); },

    note_type: function (s, a) { var w = noteWin(s, a); if (typeof a.text !== "string") { no("There is no text to type."); } setText(w, a.text); raise(s, w); },
    note_save: function (s, a) {
      var w = noteWin(s, a);
      if (!w.data.path) { no("This note has no name yet. Use Save as and give it a name."); }
      needDir(s, dirOf(w.data.path)); saveTo(s, w, find(s, w.data.path) || w.data.path);
    },
    note_save_as: function (s, a) {
      var w = noteWin(s, a), dir = needDir(s, dirOf(a.path)), name = goodName(base(a.path)), old;
      if (!extOf(name)) { name += ".txt"; }
      old = find(s, join(dir, name));
      if (old && s.fs[old].d) { no("A folder already has that name. Choose another name."); }
      if (old && !(w.data.path && same(old, w.data.path)) && !a.replace) { no("A file called \"" + name + "\" is already there. Choose another name."); }
      saveTo(s, w, old || join(dir, name));
    },
    note_open: function (s, a) {
      var k = textFile(s, a.path), w = null, i;
      for (i = s.wins.length - 1; i >= 0 && !w; i--) { if (s.wins[i].app === "notepad" && s.wins[i].desk === s.desk) { w = s.wins[i]; } }
      if (w && !w.data.path && !w.data.text) { fillNote(w, k, s.fs[k].t); raise(s, w); } else { openWin(s, { app: "notepad", path: k }); }
    },
    undo: function (s, a) { var w = noteWin(s, a); if (!w.data.undo.length) { no("There is nothing to undo."); } w.data.redo.push(w.data.text); w.data.text = w.data.undo.pop(); },
    redo: function (s, a) { var w = noteWin(s, a); if (!w.data.redo.length) { no("There is nothing to redo."); } w.data.undo.push(w.data.text); w.data.text = w.data.redo.pop(); },

    copy_text: function (s, a) { if (!a.text) { no("Select some text first."); } addClip(s, String(a.text)); },
    cut_text: function (s, a) {
      if (!a.text) { no("Select some text first."); }
      var w = noteWin(s, a), i = w.data.text.indexOf(a.text);
      if (i < 0) { no("That text is not in the note."); }
      setText(w, w.data.text.slice(0, i) + w.data.text.slice(i + String(a.text).length));
      addClip(s, String(a.text));
    },
    paste_text: function (s, a) {
      var w = noteWin(s, a), t = w.data.text, at;
      if (!s.clip.now || !s.clip.now.text) { no("There is no text to paste. Copy some text first."); }
      at = a.at === undefined || a.at === null ? t.length : Math.max(0, Math.min(t.length, Number(a.at) || 0));
      setText(w, t.slice(0, at) + s.clip.now.text + t.slice(at));
    },
    clip_use: function (s, a) {
      needHistory(s);
      var it = clipItem(s, a.id), w = frontWin(s);
      s.clip.now = { text: it.text };
      if (w && w.app === "notepad" && !stuck(s, "notepad")) { setText(w, w.data.text + it.text); }
    },
    clip_pin: function (s, a) { needHistory(s); var it = clipItem(s, a.id); it.pin = !it.pin; },
    clip_clear: function (s) {
      if (!s.clip.now && !s.clip.items.some(function (i) { return !i.pin; })) { no("There is nothing to clear."); }
      s.clip.now = null; s.clip.items = s.clip.items.filter(function (i) { return i.pin; });
    },

    mkdir: function (s, a) {
      var dir = needDir(s, dirOf(a.path)), path = join(dir, goodName(base(a.path)));
      if (find(s, path)) { no("There is already something called \"" + base(path) + "\" here. Choose another name."); }
      place(s, path, { d: true }); undoable(s, { type: "new", made: [path] });
    },
    new_file: function (s, a) {
      var dir = needDir(s, dirOf(a.path)), name = goodName(base(a.path)), path;
      if (!extOf(name)) { name += ".txt"; }
      path = join(dir, name);
      if (find(s, path)) { no("There is already something called \"" + name + "\" here. Choose another name."); }
      place(s, path, { t: "", kb: 0 }); undoable(s, { type: "new", made: [path] });
    },
    rename: function (s, a) {
      var k = need(s, a.path), to = String(a.to || ""), name, target;
      notRoot(k);
      if (to.indexOf("/") >= 0 && same(clean(dirOf(to)), dirOf(k))) { to = base(to); }
      name = goodName(to);
      if (!s.fs[k].d && !s.set.file_ext && extOf(base(k)) && !same(extOf(name), extOf(base(k)))) { name += extOf(base(k)); }
      target = join(dirOf(k), name);
      if (target === k) { return; }
      if (!same(target, k) && find(s, target)) { no("There is already something called \"" + name + "\" here. Choose another name."); }
      relocate(s, k, target); undoable(s, { type: "rename", from: k, to: target });
    },
    move: function (s, a) { moveAll(s, pathList(s, a), a.to); },
    copy: function (s, a) { copyAll(s, pathList(s, a), a.to); },
    file_copy: function (s, a) { s.clip.now = { files: pathList(s, a).map(function (p) { return need(s, p); }), cut: false }; },
    file_cut: function (s, a) { s.clip.now = { files: pathList(s, a).map(function (p) { var k = need(s, p); notRoot(k); return k; }), cut: true }; },
    file_paste: function (s, a) {
      var c = s.clip.now;
      if (!c || !c.files) { no("There are no files to paste. Copy or cut a file first."); }
      if (c.cut) { moveAll(s, c.files, a.to); s.clip.now = null; } else { copyAll(s, c.files, a.to); }
    },
    file_undo: function (s) {
      var u = s.fundo.pop();
      if (!u) { no("There is nothing to undo."); }
      if (u.type === "rename") { need(s, u.to); relocate(s, find(s, u.to), u.from); }
      else if (u.type === "move") { u.pairs.slice().reverse().forEach(function (p) { if (find(s, p[1]) && !find(s, p[0])) { relocate(s, find(s, p[1]), p[0]); } }); }
      else if (u.type === "delete") { u.paths.slice().reverse().forEach(function (p) { if (binIndex(s, p) >= 0) { restore(s, p); } }); }
      else { u.made.forEach(function (p) { var k = find(s, p); if (k) { remove(s, k); } }); }
    },
    "delete": function (s, a) {
      var binned = [];
      pathList(s, a).forEach(function (p) {
        var k = need(s, p);
        notRoot(k);
        if (under(k, "USB")) { remove(s, k); } else { toBin(s, k); binned.push(k); }
      });
      if (binned.length) { undoable(s, { type: "delete", paths: binned }); }
    },
    delete_forever: function (s, a) {
      pathList(s, a).forEach(function (p) {
        var k = a.bin ? null : find(s, p), i;
        if (k) { notRoot(k); remove(s, k); return; }
        i = binIndex(s, p);
        if (i < 0) { no("\"" + base(p) + "\" is not there."); }
        s.bin.splice(i, 1);
      });
    },
    bin_restore: function (s, a) { restore(s, a.path); },
    bin_empty: function (s) { if (!s.bin.length) { no("The Recycle Bin is already empty."); } s.bin = []; },
    zip: function (s, a) {
      var keys = pathList(s, a).map(function (p) { return need(s, p); }), to = clean(a.to), dir, name, path, inner = {}, kb = 0, d = to ? find(s, to) : null;
      if (!to || (d && s.fs[d].d)) { dir = d || dirOf(keys[0]); name = stem(base(keys[0])); }
      else { dir = needDir(s, dirOf(to)); name = goodName(base(to)); }
      if (!/\.zip$/i.test(name)) { name += ".zip"; }
      path = join(dir, name);
      if (find(s, path)) { no("\"" + name + "\" is already there. Choose another name."); }
      keys.forEach(function (k) {
        notRoot(k);
        [k].concat(kidsOf(s, k)).forEach(function (c) { var n = copyOf(s.fs[c]); delete n.od; inner[c.slice(dirOf(k).length).replace(/^\//, "")] = n; kb += n.kb || 0; });
      });
      place(s, path, { zip: inner, kb: Math.max(1, Math.ceil(kb / 2)) }); undoable(s, { type: "new", made: [path] });
    },
    unzip: function (s, a) {
      var k = need(s, a.path), z = s.fs[k].zip, to = clean(a.to) || join(dirOf(k), stem(base(k))), dest = find(s, to), made = [];
      if (!z) { no("Only a zip file can be extracted."); }
      if (dest && !s.fs[dest].d) { no("A file already has that name. Choose a folder."); }
      if (!dest) { dest = join(needDir(s, dirOf(to)), goodName(base(to))); place(s, dest, { d: true }); made.push(dest); }
      Object.keys(z).sort().forEach(function (n) {
        var path = join(dest, n), old = find(s, path);
        if (old && !(z[n].d && s.fs[old].d)) { no("\"" + base(n) + "\" is already there. Extract to another folder."); }
        if (!old) { place(s, path, copyOf(z[n])); made.push(path); }
      });
      undoable(s, { type: "new", made: made.reverse() });
    },
    go: function (s, a) { var p = viewPath(s, a.path), w = explorerWin(s); w.data.tabs[w.data.tab] = p; w.data.search = ""; unmin(w); raise(s, w); },
    view: function (s, a) { if (["xl", "large", "medium", "small", "list", "details", "tiles", "content"].indexOf(a.mode) < 0) { no("There is no view with that name."); } explorerWin(s).data.view = a.mode; },
    sort: function (s, a) { if (["name", "date", "type", "size"].indexOf(a.by) < 0) { no("Sort by name, date, type or size."); } var w = explorerWin(s); w.data.sort = a.by; w.data.desc = !!a.desc; },
    group: function (s, a) { if (["none", "name", "date", "type", "size"].indexOf(a.by) < 0) { no("Group by name, date, type or size."); } explorerWin(s).data.group = a.by; },
    tab_new: function (s, a) { var p = viewPath(s, a.path), w = explorerWin(s); w.data.tabs.push(p); w.data.tab = w.data.tabs.length - 1; },
    tab_go: function (s, a) { var w = explorerWin(s), n = Number(a.n); if (!(n >= 0 && n < w.data.tabs.length)) { no("That tab is not open."); } w.data.tab = n; },
    tab_close: function (s, a) {
      var w = explorerWin(s), n = a.n === undefined ? w.data.tab : Number(a.n);
      if (!(n >= 0 && n < w.data.tabs.length)) { no("That tab is not open."); }
      w.data.tabs.splice(n, 1);
      if (!w.data.tabs.length) { dropWin(s, w); return; }
      if (w.data.tab > n || w.data.tab >= w.data.tabs.length) { w.data.tab--; }
    },
    search: function (s, a) {
      var where = a.where || "files";
      if (["start", "files", "settings"].indexOf(where) < 0) { no("You can search Start, files or Settings."); }
      if (!String(a.text || "").trim()) { no("Type something to search for."); }
      if (where === "files") { explorerWin(s).data.search = a.text; }
      if (where === "settings") { openWin(s, { app: "settings" }); s.wins[s.wins.length - 1].data.search = a.text; }
    },
    usb_in: function (s) { usbIn(s); },
    usb_eject: function (s) { usbOut(s, true); },
    usb_pull: function (s) { usbOut(s, false); },
    keep: function (s, a) {
      var k = need(s, a.path);
      if (!under(k, "OneDrive")) { no("This only works for files in OneDrive."); }
      if (["local", "online", "always"].indexOf(a.how) < 0) { no("Choose Always keep on this device or Free up space."); }
      if (a.how !== "online" && s.fs[k].od === "online") { needNet(s); }
      [k].concat(kidsOf(s, k)).forEach(function (c) { s.fs[c].od = a.how; });
    },

    set: function (s, a) { setValue(s, a.key, a.value); },

    install: function (s, a) {
      var id = appId(s, a.app), from = a.from || "store";
      if (from !== "store" && from !== "web") { no("Get apps from the Microsoft Store or the web."); }
      if (s.apps[id] && s.apps[id].on) { no(APPS[id].name + " is already on this PC."); }
      needNet(s);
      if (from === "store" && APPS[id].from === "web") { no("That app is not in the Microsoft Store."); }
      if (APPS[id].bad) {
        if (s.set.smartscreen) { no("Windows SmartScreen stopped this download. It may not be safe."); }
        badApp(s, id);
        if (!find(s, "Downloads/" + id + ".exe")) { place(s, "Downloads/" + id + ".exe", { kb: 6200 }); }
        note(s, "security", "Threat found", "Open Windows Security to remove it.");
      }
      s.apps[id] = { on: true, update: false, startup: false };
    },
    uninstall: function (s, a) {
      var id = installed(s, a.app);
      if (APPS[id].fixed) { no("Windows needs " + APPS[id].name + ". It cannot be uninstalled."); }
      s.apps[id] = { on: false, update: false, startup: false };
      s.wins = s.wins.filter(function (w) { return w.app !== id; });
      s.run = s.run.filter(function (r) { return r.app !== id; });
      s.taskbar = s.taskbar.filter(function (x) { return x !== id; });
      s.start = s.start.filter(function (x) { return x !== id; });
    },
    update_app: function (s, a) {
      needNet(s);
      var ids = a.app === "all" ? Object.keys(s.apps).filter(function (i) { return s.apps[i].on && s.apps[i].update; }) : [installed(s, a.app)];
      if (!ids.length || (a.app !== "all" && !s.apps[a.app].update)) { no("There is no update waiting."); }
      ids.forEach(function (i) { s.apps[i].update = false; });
    },
    default_app: function (s, a) {
      var ext = String(a.ext || "").replace(/^\./, "").toLowerCase();
      if (!/^[a-z0-9]+$/.test(ext)) { no("Choose a file type, such as .txt."); }
      s.set["default_" + ext] = installed(s, a.app);
    },
    startup: function (s, a) { s.apps[installed(s, a.app)].startup = !!a.on; },
    pin: function (s, a) {
      var id = installed(s, a.app);
      if (a.to !== "taskbar" && a.to !== "start") { no("Pin to the taskbar or to Start."); }
      if (s[a.to].indexOf(id) >= 0) { no(APPS[id].name + " is already pinned there."); }
      s[a.to].push(id);
    },
    unpin: function (s, a) {
      var id = appId(s, a.app);
      if (a.from !== "taskbar" && a.from !== "start") { no("Unpin from the taskbar or from Start."); }
      if (s[a.from].indexOf(id) < 0) { no(APPS[id].name + " is not pinned there."); }
      s[a.from].splice(s[a.from].indexOf(id), 1);
    },

    printer_add: function (s, a) {
      var n = found(s.dev.found.printers, a.name);
      if (s.dev.printers.some(function (p) { return same(p.name, a.name); })) { no("That printer is already added."); }
      if (!n) { no("Windows cannot find that printer. Check it is turned on."); }
      s.dev.printers.push({ name: n, def: !s.dev.printers.length });
    },
    printer_default: function (s, a) { var p = printer(s, a.name); s.dev.printers.forEach(function (x) { x.def = x === p; }); },
    print: function (s, a) {
      var file = String(a.file || ""), copies = a.copies === undefined ? 1 : Number(a.copies), orient = a.orient || "portrait", p;
      if (!file) { no("Choose something to print."); }
      if (file.indexOf("/") >= 0) { file = need(s, file); }
      if (!(copies >= 1 && copies <= 99 && copies === Math.floor(copies))) { no("Choose from 1 to 99 copies."); }
      if (orient !== "portrait" && orient !== "landscape") { no("Choose Portrait or Landscape."); }
      p = a.printer ? printer(s, a.printer) : s.dev.printers.filter(function (x) { return x.def; })[0];
      if (!p) { no("Add a printer first."); }
      s.prints.push({ file: file, copies: copies, pages: a.pages === undefined ? "all" : a.pages, orient: orient, printer: p.name });
      s.dev.queue.push({ id: nextId(s), file: file, printer: p.name, state: "printing" });
    },
    queue_cancel: function (s, a) { s.dev.queue.splice(s.dev.queue.indexOf(job(s, a.id)), 1); },
    queue_pause: function (s, a) { var j = job(s, a.id); if (j.state === "paused") { no("That job is already paused."); } j.state = "paused"; },
    queue_resume: function (s, a) { var j = job(s, a.id); if (j.state === "printing") { no("That job is already printing."); } j.state = "printing"; },
    bt_pair: function (s, a) {
      var n = found(s.dev.found.bt, a.name);
      if (!s.set.bluetooth) { no("Turn Bluetooth on first."); }
      if (s.dev.bt.some(function (b) { return same(b.name, a.name); })) { no("That device is already paired."); }
      if (!n) { no("That device was not found. Check it is on and nearby."); }
      s.dev.bt.push({ name: n, on: true, battery: 80 });
    },
    bt_remove: function (s, a) {
      var b = s.dev.bt.filter(function (x) { return same(x.name, a.name); })[0];
      if (!b) { no("That device is not paired."); }
      s.dev.bt.splice(s.dev.bt.indexOf(b), 1);
    },
    wifi_join: function (s, a) {
      var n = (s.dev.found.wifi || []).filter(function (x) { return same(x.name, a.name); })[0];
      if (s.set.airplane || !s.set.wifi) { no("Turn Wi-Fi on first."); }
      if (!n) { no("That network is not in range."); }
      if (n.secure && a.pass !== n.pass && !(a.pass === undefined && s.net.last === n.name)) { no("That password is not right. Try again."); }
      joinWifi(s, n.name);
    },
    wifi_leave: function (s) { if (!s.net.wifi) { no("You are not connected to Wi-Fi."); } s.net.wifi = null; s.net.last = null; },

    snip: function (s, a) {
      if (["rect", "window", "full", "free"].indexOf(a.mode) < 0) { no("Choose Rectangle, Window, Full screen or Freeform."); }
      installed(s, "snip");
      s.shots = { name: "Screenshot " + NOW.replace(":", "") + "00.png", mode: a.mode, marked: false, saved: null };
      if (a.of !== undefined) { s.shots.of = a.of; }
      s.clip.now = { image: s.shots.name };
    },
    snip_mark: function (s) { if (!s.shots) { no("Take a snip first."); } s.shots.marked = true; },
    snip_save: function (s, a) {
      if (!s.shots) { no("Take a snip first."); }
      var dir = needDir(s, dirOf(a.path)), name = goodName(base(a.path)), path;
      if (!extOf(name)) { name += ".png"; }
      path = join(dir, name);
      if (find(s, path)) { no("\"" + name + "\" is already there. Choose another name."); }
      place(s, path, { kb: 240 }); s.shots.saved = path;
    },
    print_screen: function (s) {
      s.shots = { name: "Screenshot " + NOW.replace(":", "") + "00.png", mode: "full", marked: false, saved: null };
      s.clip.now = { image: s.shots.name };
    },

    note_clear: function (s, a) {
      var left = a.id === "all" ? [] : s.notes.filter(function (n) { return String(n.id) !== String(a.id); });
      if (left.length === s.notes.length) { no("There is no notification to clear."); }
      s.notes = left;
    },
    focus_start: function (s, a) {
      var min = Number(a.min);
      if (!(min >= 5 && min <= 240)) { no("Choose from 5 to 240 minutes."); }
      if (s.focus) { no("A focus session is already running."); }
      s.focus = { min: min, dnd: s.set.dnd }; s.set.dnd = true;
    },
    focus_stop: function (s) { if (!s.focus) { no("No focus session is running."); } s.set.dnd = !!s.focus.dnd; s.focus = null; },

    pin_set: function (s, a) { if (!/^\d{4,}$/.test(String(a.pin))) { no("A PIN needs at least 4 numbers."); } s.pin = String(a.pin); },
    account_add: function (s, a) {
      var name = String(a.name || "").trim(), kind = kindOf(a.kind || "standard");
      if (!name) { no("Type a name for the account."); }
      if (s.accounts.some(function (x) { return same(x.name, name); })) { no("An account with that name already exists."); }
      s.accounts.push({ name: name, kind: kind });
    },
    account_kind: function (s, a) { var x = account(s, a.name), kind = kindOf(a.kind); if (kind !== x.kind) { keepAdmin(s, x); x.kind = kind; } },
    account_remove: function (s, a) {
      var x = account(s, a.name);
      if (same(x.name, s.user)) { no("You cannot remove the account you are using."); }
      keepAdmin(s, x); s.accounts.splice(s.accounts.indexOf(x), 1);
    },

    update_check: function (s) { needNet(s); if (s.upd.paused) { no("Updates are paused. Select Resume updates first."); } s.upd.checked = true; },
    update_install: function (s) {
      needNet(s);
      if (s.upd.paused) { no("Updates are paused. Select Resume updates first."); }
      var ready = s.upd.list.filter(function (u) { return u.state === "ready"; });
      if (!ready.length) { no("There are no updates to install."); }
      ready.forEach(function (u) { u.state = u.restart || /security|cumulative/i.test(u.name) ? "restart" : "installed"; });
    },
    update_pause: function (s, a) { var w = Number(a.weeks); if (!(w >= 1 && w <= 5)) { no("You can pause for 1 to 5 weeks."); } s.upd.paused = w; },
    update_resume: function (s) { if (!s.upd.paused) { no("Updates are not paused."); } s.upd.paused = 0; },

    scan: function (s, a) {
      if (["quick", "full", "offline"].indexOf(a.kind) < 0) { no("Choose a quick, full or offline scan."); }
      s.sec.scans.push(a.kind);
      Object.keys(s.apps).forEach(function (id) { if (APPS[id] && APPS[id].bad && s.apps[id].on) { badApp(s, id); } });
      if (a.kind === "offline") { restartPc(s); }
    },
    threat_remove: function (s, a) {
      var t = s.sec.threats.filter(function (x) { return same(x.name, a.name); })[0], k;
      if (!t) { no("That threat is not in the list."); }
      s.sec.threats.splice(s.sec.threats.indexOf(t), 1); s.sec.quarantined.push(t.name);
      k = t.file ? find(s, t.file) : null;
      if (k) { remove(s, k); }
      Object.keys(s.apps).forEach(function (id) { if (APPS[id] && APPS[id].bad && APPS[id].bad.test(t.name)) { s.apps[id] = { on: false, update: false, startup: false }; } });
    },

    mail_open: function (s, a) { mailOf(s, a.id).read = true; },
    mail_link: function (s, a) {
      var m = mailOf(s, a.id), w;
      if (!m.link) { no("This email has no link."); }
      openWin(s, { app: "browser" });
      w = s.wins[s.wins.length - 1];
      w.data.page = m.link; w.data.blocked = !!(m.scam && s.set.smartscreen);
      m.clicked = true;
    },
    mail_delete: function (s, a) { mailOf(s, a.id).state = "deleted"; },
    mail_report: function (s, a) { mailOf(s, a.id).state = "reported"; },

    perm: function (s, a) {   // app permissions: {what: "camera"|"microphone"|"location", app?, on}
      var p = s.perm[a.what]; if (!p) { no("Choose Camera, Microphone or Location."); }
      if (!a.app) { p.on = !!a.on; return; }
      if (!has(p.apps, a.app)) { no("That app does not ask for this."); }
      if (!p.on) { no("Turn on the access switch at the top first."); }
      p.apps[a.app] = !!a.on;
    },
    end_task: function (s, a) {
      var r = s.run.filter(function (x) { return same(x.name, a.name) || (x.app && same(x.app, a.name)); })[0];
      if (!r) { no("That program is not running."); }
      if (r.name === "System") { no("Windows needs System. You cannot end it."); }
      s.run.splice(s.run.indexOf(r), 1);
      if (r.app) { s.wins = s.wins.filter(function (w) { return w.app !== r.app; }); }
    },
    cleanup: function (s, a) {
      var items = list(a.items), freed = 0, any = false;
      if (!items.length) { no("Tick something to clean up first."); }
      items.forEach(function (i) {
        if (!has(s.store.temp, i)) { no("There is nothing called \"" + i + "\" to clean."); }
        freed += s.store.temp[i];
        if (s.store.temp[i]) { any = true; }
        s.store.temp[i] = 0;
        if (i === "recycle") { any = any || s.bin.length > 0; s.bin = []; }
        if (i === "downloads") { childrenOf(s, "Downloads").forEach(function (k) { any = true; remove(s, k); }); }
      });
      if (!any) { no("There is nothing left to clean up there."); }
      s.store.free = Math.min(s.store.total, s.store.free + freed);
    },
    router_restart: function (s) { s.net.router = "ok"; if (s.set.wifi && !s.set.airplane && s.net.last) { s.net.wifi = s.net.last; } },
    troubleshoot: function (s, a) {
      var w = a.what;
      if (w === "network") {
        s.set.airplane = false; s.set.wifi = true;
        if (s.net.last) { s.net.wifi = s.net.last; }
        if (s.net.router !== "ok") { note(s, "settings", "Troubleshooter", "Turn your router off and on again."); }
      } else if (w === "audio") { s.set.mute = false; s.set.volume = Math.max(s.set.volume, 30); }
      else if (w === "printer") { s.dev.queue.forEach(function (j) { j.state = "printing"; }); }
      else if (w === "bluetooth") { setValue(s, "bluetooth", true); }
      else if (w === "windows_update") { s.upd.paused = 0; }
      else { no("There is no troubleshooter for that."); }
    },
    backup_run: function (s, a) {
      var folders = list(a.folders);
      needNet(s);
      if (!folders.length) { no("Choose at least one folder to back up."); }
      folders = folders.map(function (f) { return needDir(s, f); });
      s.backup.folders = folders; s.backup.on = true; s.backup.done = true; s.backup.copy = snapshotFiles(s, folders);
    },
    backup_drive: function (s) {
      var folders = ["Desktop", "Documents", "Pictures"], k;
      if (!s.dev.usb) { no("Plug in a drive first."); }
      s.backup.drive = true; s.backup.done = true;
      var copy = snapshotFiles(s, folders);
      for (k in copy) { if (has(copy, k)) { s.backup.copy[k] = copy[k]; } }
    },
    restore_file: function (s, a) {
      var k, path = "";
      if (a.from === "bin") { restore(s, a.path); return; }
      if (!s.backup.done) { no("There is no backup to restore from."); }
      k = findKey(s.backup.copy, a.path);
      if (!k) { no("That file is not in the backup."); }
      if (a.from === "drive" && !s.dev.usb) { no("Plug in the backup drive first."); }
      if (a.from !== "drive") { needNet(s); }
      parts(dirOf(k)).forEach(function (n) { path = join(path, n); if (!find(s, path)) { place(s, path, { d: true }); } });
      [k].concat(Object.keys(s.backup.copy).filter(function (c) { return inside(c, k); })).forEach(function (c) { s.fs[find(s, c) || c] = copyOf(s.backup.copy[c]); });
    },
    point_make: function (s, a) {
      var name = String(a.name || "").trim();
      if (!name) { no("Type a name for the restore point."); }
      s.points.push({ name: name, state: { apps: copyOf(s.apps) } });
    },
    point_use: function (s, a) {
      var p = s.points.filter(function (x) { return same(x.name, a.name); })[0];
      if (!p) { no("There is no restore point with that name."); }
      if (p.state && p.state.apps) { s.apps = copyOf(p.state.apps); }
      restartPc(s);
    },
    reset_pc: function (s, a) {
      var fresh = newState(s.world);
      if (typeof a.keep !== "boolean") { no("Choose Keep my files or Remove everything."); }
      s.apps = fresh.apps; s.set = fresh.set; s.taskbar = fresh.taskbar; s.start = fresh.start; s.sec = fresh.sec; s.points = [];
      if (!a.keep) {
        s.fs = {}; ROOTS.forEach(function (r) { place(s, r, { d: true }); });
        s.bin = []; s.notes = []; s.dev.usb = false; s.stick = {};
      }
      restartPc(s);
      s.reset = { keep: a.keep };
    },

    voice_type: function (s, a) { var w = noteWin(s, a); if (!a.text) { no("Say something first."); } setText(w, w.data.text + a.text); },
    magnify: function (s, a) {
      var z = a.to === "off" ? 0 : Number(a.to);
      if (z === 0) { s.set.magnifier = false; return; }
      setValue(s, "zoom", z); s.set.magnifier = true;
    },
    narrate: function (s, a) { s.set.narrator = !!a.on; }
  };

  /* Keyboard shortcuts. Each gives [action, args], or null when it only opens a panel or needs a selection. */
  function shortcut(s, c) {
    var w = frontWin(s), note = w && w.app === "notepad", ex = w && w.app === "explorer";
    function onFront(name, extra) {
      if (!w) { return null; }
      var a = { id: w.id }, k;
      for (k in extra) { a[k] = extra[k]; }
      return [name, a];
    }
    switch (c) {
      case "win": case "win+v": case "win+a": case "win+n": case "win+tab": case "win+z": case "win+h": case "win+s": case "win+p": case "win+.":
      case "ctrl+a": case "ctrl+c": case "ctrl+x": case "f2": case "delete": case "enter": return null;
      case "win+e": return ["open", { app: "explorer" }];
      case "win+i": return ["open", { app: "settings" }];
      case "win+l": return ["lock", {}];
      case "win+d": return ["show_desktop", {}];
      case "win+shift+s": return ["open", { app: "snip" }];
      case "ctrl+shift+esc": return ["open", { app: "taskmgr" }];
      case "prtscn": return ["print_screen", {}];
      case "win+left": case "win+right":
        if (!w) { return null; }
        var side = c.slice(4), other = side === "left" ? "right" : "left";
        if (w.snap === other || w.snap === "t" + other.charAt(0) || w.snap === "b" + other.charAt(0)) { return onFront("snap", { to: null }); }
        return onFront("snap", { to: side });
      case "win+up":
        if (w && (w.snap === "left" || w.snap === "right")) { return onFront("snap", { to: "t" + w.snap.charAt(0) }); }
        return w ? onFront("max") : null;
      case "win+down":
        if (!w) { return null; }
        if (w.state === "max") { return onFront("restore"); }
        if (w.snap === "tl" || w.snap === "tr") { return onFront("snap", { to: w.snap === "tl" ? "left" : "right" }); }
        return onFront("min");
      case "alt+tab":
        var all = onDesk(s);
        if (!all.length) { return null; }
        var next = all[all.length - (all.length > 1 && all[all.length - 1].state !== "min" ? 2 : 1)];
        return ["switch", { id: next.id, app: next.app }];
      case "alt+f4": return w ? ["close", { id: w.id, app: w.app }] : null;
      case "win+ctrl+d": return ["desk_new", {}];
      case "win+ctrl+left": return s.desk > 0 ? ["desk_go", { n: s.desk - 1 }] : null;
      case "win+ctrl+right": return s.desk < s.desks.length - 1 ? ["desk_go", { n: s.desk + 1 }] : null;
      case "win+ctrl+f4": return ["desk_close", { n: s.desk }];
      case "win+plus": return ["magnify", { to: s.set.magnifier ? Math.min(400, s.set.zoom + 100) : s.set.zoom }];
      case "win+esc": return ["magnify", { to: "off" }];
      case "win+ctrl+enter": return ["narrate", { on: !s.set.narrator }];
      case "ctrl+z": return note ? ["undo", { id: w.id }] : ["file_undo", {}];
      case "ctrl+y": return note ? ["redo", { id: w.id }] : null;
      case "ctrl+s": return note ? ["note_save", { id: w.id }] : null;
      case "ctrl+v":
        if (note) { return ["paste_text", { id: w.id }]; }
        if (ex && s.clip.now && s.clip.now.files) { return ["file_paste", { to: w.data.tabs[w.data.tab] }]; }
        return null;
    }
    return no("That shortcut does nothing on this practice PC.");
  }
  function normCombo(c) {
    return String(c || "").toLowerCase().replace(/\s+/g, "").replace(/windows/g, "win").replace(/printscreen|prtsc$/g, "prtscn").replace(/arrow(left|right|up|down)|(left|right|up|down)arrow/g, "$1$2").replace(/\+esc(ape)?$/, "+esc").replace(/\+period$/, "+.");
  }

  /* ---------- 5. The machine ---------- */

  var POWER = ["power_on", "unlock", "signin", "lock", "sleep", "wake", "restart", "shutdown"];
  var LOCKED = { off: "The PC is off. Turn it on first.", lock: "The PC is locked. Sign in first.", signin: "Sign in first.", sleep: "The PC is asleep. Wake it first." };

  function copyInto(target, source) {
    var k;
    for (k in target) { if (has(target, k) && !has(source, k)) { delete target[k]; } }
    for (k in source) { if (has(source, k)) { target[k] = source[k]; } }
  }

  var SPECS = {};    // name -> the parts of a PC, for win.specs (js/pc-world.js). Without specs the PC is as it always was
  var WORLDS = {};   // name -> function (s): changes a new PC into somebody else's
  var AFTER = {};    // name -> function (s): keeps that world's own state right after every action (s.world is the name)
  function newState(world) { var s = baseState(); if (world) { s.world = world; WORLDS[world](s); } return s; }
  function settle(s) { online(s); if (s.world && AFTER[s.world]) { AFTER[s.world](s); } }
  /* A world's own apps, actions and after-step. The actions do nothing on any other PC. */
  function extend(world, o) {
    Object.keys(o.apps || {}).forEach(function (id) { APPS[id] = app(o.apps[id].name, o.apps[id]); APPS[id].world = world; });
    Object.keys(o.acts || {}).forEach(function (name) {
      ACT[name] = function (s, a) { if (s.world !== world) { no("This practice PC cannot do that."); } o.acts[name](s, a); };
      G.WinRun.ACTIONS.push(name);
    });
    AFTER[world] = o.after;
  }
  function Machine() { this.s = baseState(); this.listeners = []; this.bad = []; this.startBad = []; }
  Machine.prototype.on = function (fn) { this.listeners.push(fn); };
  /* Does one action on the state. Throws Fail; returns the list of [name, args] to log. */
  Machine.prototype.run = function (name, args) {
    var s = this.s, done = [[name, args]], combo, step;
    if (POWER.indexOf(name) < 0 && s.power !== "on") { no(LOCKED[s.power] || "The PC is not ready."); }
    if (name === "key") {
      combo = normCombo(args.combo);
      step = shortcut(s, combo);
      done = [["key", { combo: combo }]];
      if (step) { ACT[step[0]](s, step[1]); done.unshift(step); }
    } else {
      if (!has(ACT, name)) { no("This practice PC cannot do that."); }
      ACT[name](s, args);
    }
    settle(s);
    return done;
  };
  Machine.prototype.attempt = function (name, args) {
    var before = JSON.stringify(this.s);
    try { return { done: this.run(name, args) }; }
    catch (e) {
      copyInto(this.s, JSON.parse(before));
      if (!(e instanceof Fail) && typeof console !== "undefined") { console.error(e); }
      return { message: e instanceof Fail ? e.message : "That did not work. Try again." };
    }
  };
  Machine.prototype.act = function (name, args) {
    args = copyOf(args || {});
    var r = this.attempt(name, args), s = this.s, self = this;
    if (!r.done) {
      s.tried.push([name, args]); if (s.tried.length > 100) { s.tried.shift(); }
      return { ok: false, message: r.message };
    }
    r.done.forEach(function (entry) {
      var last = s.log[s.log.length - 1];
      /* Typing gives many note_type acts in a row: the log keeps only the newest one. */
      if (entry[0] === "note_type" && last && last[0] === "note_type" && last[1].id === entry[1].id) { s.log.pop(); }
      s.log.push(copyOf(entry));
    });
    while (s.log.length > 500) { s.log.shift(); }
    var told = r.done[r.done.length - 1];
    self.listeners.forEach(function (fn) { fn(told[0], told[1]); });
    return { ok: true };
  };
  Machine.prototype.save = function () { return JSON.stringify(this.s); };
  Machine.prototype.load = function (text) {
    var d;
    try { d = JSON.parse(text); } catch (e) { d = null; }
    if (!d || !d.fs || !d.set || !d.wins) { return { ok: false, message: "The saved work could not be read. Select Start again." }; }
    var world = this.s.world, fresh = newState(world), k;
    for (k in fresh) { if (!has(d, k)) { d[k] = fresh[k]; } }
    if (world) { for (k in fresh.apps) { if (!has(d.apps, k)) { d.apps[k] = fresh.apps[k]; } } }   // work saved before the world had these apps
    copyInto(this.s, d);
    settle(this.s);
    return { ok: true };
  };

  function merge(target, source) {
    Object.keys(source).forEach(function (k) {
      var v = source[k];
      if (v && typeof v === "object" && !Array.isArray(v) && target[k] && typeof target[k] === "object" && !Array.isArray(target[k])) { merge(target[k], v); }
      else { target[k] = copyOf(v); }
    });
  }
  function parents(s, path) {
    var made = "";
    parts(dirOf(path)).forEach(function (n) {
      made = join(made, n);
      var k = find(s, made);
      if (k) { made = k; } else { place(s, made, { d: true }); }
    });
    return made;
  }

  function machine(win) {
    var pc = new Machine(), s = pc.s;
    win = win || {};
    if (win.world) { s.world = win.world; WORLDS[win.world](s); }   // other people and files (js/pc-world.js)
    Object.keys(win.files || {}).forEach(function (p) {
      var v = win.files[p], dir = parents(s, p), path = find(s, p) || join(dir, base(p)), node;
      if (v === null) { node = { d: true }; } else if (typeof v === "string") { node = { t: v }; } else { node = copyOf(v); }
      if (under(path, "USB")) { s.dev.usb = true; if (!s.fs.USB) { place(s, "USB", { d: true }); } }
      place(s, path, node);
    });
    list(win.remove).forEach(function (p) { var k = find(s, p); if (k) { remove(s, k); } });
    Object.keys(win.set || {}).forEach(function (key) { s.set[key] = copyOf(win.set[key]); });
    if (s.set.airplane) { s.set.wifi = false; s.set.bluetooth = false; }
    if (!s.set.wifi) { s.net.wifi = null; }
    if (win.specs) {   // the parts of this PC (Settings > System > About, Task Manager > Performance): a name from js/pc-world.js or an object
      s.specs = copyOf(typeof win.specs === "string" ? SPECS[win.specs] : win.specs);
      if (s.specs.store) { merge(s.store, s.specs.store); delete s.specs.store; }
      if (s.specs.user) { s.user = s.specs.user; s.accounts = [{ name: s.user, kind: "administrator" }]; }
    }
    if (win.state) { merge(s, win.state); }
    if (s.dev.usb && !s.fs.USB) { s.fs.USB = { d: true, kb: 0, date: NOW }; }
    online(s);
    list(win.open).forEach(function (o) {
      var id = Array.isArray(o) ? o[0] : o, a = copyOf((Array.isArray(o) && o[1]) || {});
      a.app = id;
      try { openWin(s, a); } catch (e) { pc.startBad.push({ name: "open", args: a, message: e.message }); }
    });
    if (win.power) { s.power = win.power; }
    (win.before || []).forEach(function (step) {
      var r = pc.attempt(step[0], copyOf(step[1] || {}));
      if (!r.done) { pc.startBad.push({ name: step[0], args: step[1], message: r.message }); }
    });
    settle(s);
    return pc;
  }

  /* ---------- 6. Marking a task ---------- */

  /* A check is {type, label, fail, ...}; type is file, gone, in_bin, count, window, closed, is or did. */

  /* "a.b[name=Some thing].c": a [key=value] step picks one item of a list. */
  function look(s, what) {
    var cur = s, re = /\[([^=\]]+)=([^\]]*)\]|([^.\[\]]+)/g, m;
    while ((m = re.exec(String(what)))) {
      if (cur === null || cur === undefined) { return undefined; }
      if (m[1] !== undefined) {
        var key = m[1], val = m[2];
        cur = (Array.isArray(cur) ? cur : []).filter(function (x) { return x && norm(x[key]) === norm(val); })[0];
      } else { cur = cur[m[3]]; }
    }
    return cur;
  }
  /* Is "got" what "want" says? Text ignores case and extra spaces; an object needs only the keys that "want" names. */
  function matches(got, want) {
    if (typeof want === "string") { return (typeof got === "string" || typeof got === "number") && norm(got) === norm(want); }
    if (Array.isArray(want)) { return Array.isArray(got) && got.length === want.length && want.every(function (w, i) { return matches(got[i], w); }); }
    if (want && typeof want === "object") { return !!got && typeof got === "object" && Object.keys(want).every(function (k) { return matches(got[k], want[k]); }); }
    return got === want;
  }
  function contains(listOf, want) {
    return Array.isArray(listOf) && listOf.some(function (x) { return matches(x, want) || (typeof want === "string" && x && typeof x === "object" && matches(x.name, want)); });
  }

  function markWindow(c, s) {
    var desk = s.desk, front = frontWin(s);
    var hits = s.wins.filter(function (w) {
      if (w.app !== c.app) { return false; }
      if (c.state !== undefined && w.state !== c.state) { return false; }
      if (c.snap !== undefined && (w.snap || null) !== (c.snap || null)) { return false; }
      if (c.desk !== undefined && w.desk !== c.desk) { return false; }
      if (c.front && (!front || front.id !== w.id || w.desk !== desk)) { return false; }
      if (c.path !== undefined) {
        var p = w.data.tabs ? w.data.tabs[w.data.tab] : w.data.path;
        if (!p || !same(p, clean(c.path))) { return false; }
      }
      return true;
    });
    return c.open === false ? !hits.length : !!hits.length;
  }

  function markOne(c, pc) {
    var s = pc.s, k, n, v;
    switch (c.type) {
      case "file":
        k = find(s, c.path);
        if (!k) { return false; }
        n = s.fs[k];
        if (c.is === "file" && n.d) { return false; }
        if (c.is === "dir" && !n.d) { return false; }
        if ((c.has !== undefined || c.exact !== undefined || c.lacks !== undefined) && n.t === undefined) { return false; }
        if (c.has !== undefined && !list(c.has).every(function (t) { return norm(n.t).indexOf(norm(t)) >= 0; })) { return false; }
        if (c.exact !== undefined && norm(n.t) !== norm(c.exact)) { return false; }
        return !(c.lacks !== undefined && list(c.lacks).some(function (t) { return norm(n.t).indexOf(norm(t)) >= 0; }));
      case "gone": return !find(s, c.path);
      case "in_bin": return s.bin.some(function (b) { return same(base(b.path), c.name) || same(b.path, clean(c.name)); });
      case "count":
        k = find(s, c.path);
        return !!k && childrenOf(s, k).filter(function (x) { return !c.is || (c.is === "dir") === !!s.fs[x].d; }).length === c.n;
      case "window": return markWindow(c, s);
      case "closed": return !s.wins.some(function (w) { return w.app === c.app; });
      case "is":
        v = look(s, c.what);
        if (c.is !== undefined) { return matches(v, c.is); }
        if (c.min !== undefined || c.max !== undefined) { return typeof v === "number" && (c.min === undefined || v >= c.min) && (c.max === undefined || v <= c.max); }
        if (c.has !== undefined) { return list(c.has).every(function (x) { return typeof v === "string" ? norm(v).indexOf(norm(x)) >= 0 : contains(v, x); }); }
        if (c.lacks !== undefined) { return !list(c.lacks).some(function (x) { return contains(v, x); }); }
        if (c.len !== undefined) { return Array.isArray(v) && v.length === c.len; }
        return false;
      case "did":
        return (c.any ? s.log.concat(s.tried) : s.log).filter(function (e) { return e[0] === c.act && (!c.args || matches(e[1], c.args)); }).length >= (c.min === undefined ? 1 : c.min);
    }
    return false;
  }

  function mark(task, pc) {
    pc = pc || machine(task.win);
    return (task.checks || []).map(function (c) {
      var ok = false;
      try { ok = markOne(c, pc); } catch (e) { if (typeof console !== "undefined") { console.error(e); } }
      return { ok: ok, message: c.fail || "Not done yet. Read the task again and try once more." };
    });
  }
  function solve(task, pc) {
    pc = pc || machine(task.win);
    pc.bad = [];
    ((task.win && task.win["do"]) || []).forEach(function (step, i) {
      var r = pc.act(step[0], step[1]);
      if (!r.ok) { pc.bad.push({ i: i, name: step[0], args: step[1], message: r.message }); }
    });
    return pc;
  }

  G.WinRun = { worlds: WORLDS, specs: SPECS, extend: extend, tools: { no: no, find: find, place: place, needNet: needNet, base: base, address: address }, machine: machine, mark: mark, solve: solve, APPS: APPS, KEYS: KEYS, ACTIONS: Object.keys(ACT).concat("key") };
  if (typeof module !== "undefined" && module.exports) { module.exports = G.WinRun; }
}(typeof window !== "undefined" ? window : globalThis));
