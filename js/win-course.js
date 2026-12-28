/* The Windows 11 course (/windows-course/): the screen of the practice PC, as window.WinCourse.
   Load order: js/win-run.js (the practice PC), js/win-icons.js, this file, the app files, js/py-course.js.
   Nothing here can touch the visitor's own computer.

   Parts of this file:
   1. Registry: WinCourse.app, WinCourse.panel, WinCourse.effect
   2. Small helpers
   3. The desktop (makeShell): ui helpers, menus, dialogs, power screens, icons, windows, snap,
      taskbar, Start, Task View, Alt+Tab, clipboard, voice typing, keys, render
   4. The editor (Submit, Start again, Undo, Full screen, saved work)
   5. The fallback Clock app

   HOW TO WRITE AN APP (in your own file, loaded after this one):

     WinCourse.app("calc", {
       title: "Calculator", icon: "calc", w: 340, h: 460,      // w, h: opening size in px
       make: function (win, body, ui) {                        // once: build the DOM in body
         body.out = ui.el("p", "wa-calc-out");
         body.appendChild(body.out);
         body.appendChild(ui.button("wa-calc-btn", "Copy", function () {
           ui.act("copy_text", { text: body.out.textContent });
         }));
       },
       update: function (win, body, ui) {                      // after every change: patch only
         body.out.textContent = ui.pc.s.set.volume;
       }
     });

   Optional in the definition: title as function (win) -> text; focus(win, body, ui) (called when the window is opened);
   close(win, body, ui) (the window has gone); beforeClose(win, body, ui) (false keeps the window open, to ask about unsaved work); menuFor(path, ui) -> extra menu items for a file, added to the desktop
   icon menu (not for the "explorer" app: it builds its own menus).
   win is the object in ui.pc.s.wins; it changes, so always use the one you are given.
   body is the window's content box (position: relative; it scrolls). Keep your own CSS selectors starting with ".win-desk".

   WinCourse.panel("quick" | "notices", { make: function (body, ui), update: function (body, ui) })
   WinCourse.worlds.garden = {...}   the words and screens of another world (win.world, js/pc-world.js); WinCourse.own(s, "shop") reads one,
     or gives undefined on the Moonlight PC. Names: "app-<id>" (a whole screen, js/win-apps.js), shop, player, picture, sayings, pcName, themes, gaming, sample.
   WinCourse.effect(function (s, desk, ui))   runs after every change (night light, text size, contrast and so on).
     The desk also carries data-set-<key> attributes for every on/off and choice setting.

   ui:
     ui.pc                         the practice PC (ui.pc.s is the state)
     ui.root                       the desktop element (.win-desk)
     ui.touch, ui.phone            true: touch screen / desktop narrower than 640px
     ui.el(tag, cls, text)         a new element
     ui.icon(name)                 a span holding WinIcons[name]
     ui.button(cls, text, fn)      a button
     ui.act(name, args)            pc.act, and tells the learner when it fails. Returns {ok, message}
     ui.menu(items, at)            at: an element or {x, y} (clientX, clientY). item: {label, icon, key, fn, off, checked, sep, items}
     ui.onMenu(node, fn(at))       right-click, long press, Shift+F10 and the Menu key
     ui.dialog({title, text, node, input, choices, buttons: [{label, main, fn(value)}]})
                                   input: true or the starting text. choices: texts or {value, label}. fn returns false to stay open.
                                   Returns {close(), el}
     ui.toast(title, text)         a short notice on the desktop
     ui.announce(text)             read out by screen readers only
     ui.openFile(path)             opens a file or folder in its app
     ui.fileIcon(path)             icon name for a file or folder
     ui.fileName(path)             the name as shown (hides the ending when "File name extensions" is off)
     ui.appName(id), ui.appIcon(id)
     ui.showPanel(id), ui.closeAll()   open a panel ("quick", "notices") / close Start, panels and menus */
(function (G) {
  "use strict";
  var Run = G.WinRun;

  /* ---------- 1. Registry ---------- */

  var APPS = {}, PANELS = {}, EFFECTS = [], OWN = {};
  function own(s, what) { return s.world && OWN[s.world] ? OWN[s.world][what] : undefined; }
  function addApp(id, def) { APPS[id] = def; }
  function addPanel(id, def) { PANELS[id] = def; }
  function addEffect(fn) { EFFECTS.push(fn); }

  /* ---------- 2. Small helpers ---------- */

  var DOC = G.document;
  var TOUCH = !!(G.matchMedia && G.matchMedia("(pointer: coarse)").matches);
  var REDUCE = !!(G.matchMedia && G.matchMedia("(prefers-reduced-motion: reduce)").matches);
  var startView = "category";   // Start, All: the choice is kept while the page is open
  var deskView = "medium", deskSort = "none";

  function el(tag, cls, text) {
    var e = DOC.createElement(tag);
    if (cls) { e.className = cls; }
    if (text !== undefined && text !== null) { e.textContent = text; }
    return e;
  }
  function button(cls, text, fn) {
    var b = el("button", cls, text);
    b.type = "button";
    if (fn) { b.addEventListener("click", fn); }
    return b;
  }
  function svg(name) { var i = G.WinIcons || {}; return i[name] || i["file-other"] || ""; }
  function icon(name) { var s = el("span", "win-ico"); s.setAttribute("aria-hidden", "true"); s.innerHTML = svg(name); return s; }
  function iconButton(cls, name, label, fn) {
    var b = button(cls, "", fn);
    b.appendChild(icon(name));
    b.setAttribute("aria-label", label);
    b.title = label;
    return b;
  }
  function labelled(cls, name, text, fn) {
    var b = button(cls, "", fn);
    b.appendChild(icon(name));
    b.appendChild(el("span", "win-lab", text));
    return b;
  }
  function empty(node) { while (node.firstChild) { node.removeChild(node.firstChild); } }
  function focus(node) { if (node && node.focus) { node.focus({ preventScroll: true }); } }
  function base(p) { var a = String(p).split("/"); return a[a.length - 1]; }
  function ext(p) { var n = base(p), i = n.lastIndexOf("."); return i > 0 ? n.slice(i + 1).toLowerCase() : ""; }
  function children(s, dir) {
    var d = dir.toLowerCase() + "/";
    return Object.keys(s.fs).filter(function (k) { return k.toLowerCase().indexOf(d) === 0 && k.indexOf("/", d.length) < 0; });
  }
  function appName(id) { return id === "bin" ? "Recycle Bin" : Run.APPS[id] ? Run.APPS[id].name : id; }
  function appIcon(id, s) {
    if (id === "bin") { return s && s.bin.length ? "bin-full" : "bin-empty"; }
    return APPS[id] && APPS[id].icon ? APPS[id].icon : id;
  }
  var EXT_ICONS = { txt: "file-text", jpg: "file-image", jpeg: "file-image", png: "file-image", mp3: "file-music", mp4: "file-video", zip: "file-zip", exe: "file-app" };
  var SPECIAL = { documents: "documents", downloads: "downloads", pictures: "pictures", music: "music", videos: "videos", onedrive: "onedrive", desktop: "desktop", usb: "usb" };
  var SIDES = ["left", "right", "tl", "tr", "bl", "br"];
  var SNAP_NAMES = { left: "left half", right: "right half", tl: "top left", tr: "top right", bl: "bottom left", br: "bottom right" };
  var LAYOUTS = [["left", "right"], ["tl", "tr", "bl", "br"], ["left", "tr", "br"], ["tl", "bl", "right"]];
  var CATEGORIES = [
    ["Tools", ["calc", "clock", "explorer", "settings", "snip", "taskmgr"]],
    ["Internet", ["browser", "mail", "store"]],
    ["Writing and creating", ["notepad", "paint", "poster-maker"]],
    ["Media", ["photos", "player"]],
    ["Safety", ["backup", "security"]],
    ["Other", ["seat-planner", "film-quiz", "free-codec-pack"]]
  ];
  var PAGES = [
    ["Display", "system/display", "screen brightness night light scale resolution monitor second"],
    ["Sound", "system/sound", "volume mute speakers audio"],
    ["Notifications", "system/notifications", "do not disturb"],
    ["Focus", "system/focus", "timer concentrate"],
    ["Power & battery", "system/power", "sleep energy saver"],
    ["Storage", "system/storage", "space cleanup disk temporary files"],
    ["Multitasking", "system/multitasking", "snap windows desktops"],
    ["Clipboard", "system/clipboard", "copy paste history"],
    ["Recovery", "system/recovery", "reset this pc restore point"],
    ["About", "system/about", "version name"],
    ["Bluetooth & devices", "bluetooth", "mouse headphones"],
    ["Printers & scanners", "bluetooth/printers", "print queue"],
    ["Wi-Fi", "network/wifi", "wifi network internet password"],
    ["Network & internet", "network", "airplane hotspot reset"],
    ["Background", "personalisation/background", "wallpaper picture"],
    ["Colors", "personalisation/colors", "colours dark light mode accent theme"],
    ["Taskbar", "personalisation/taskbar", "align hide position"],
    ["Start", "personalisation/start", "start menu pinned recent"],
    ["Lock screen", "personalisation/lockscreen", "picture"],
    ["Installed apps", "apps/installed", "uninstall remove"],
    ["Default apps", "apps/default", "open with"],
    ["Startup apps", "apps/startup", "slow start"],
    ["Sign-in options", "accounts/signin", "pin password hello"],
    ["Other users", "accounts/others", "account family add"],
    ["Date & time", "time/date", "clock"],
    ["Typing", "time/typing", "spelling keyboard"],
    ["Text size", "accessibility/textsize", "bigger letters"],
    ["Magnifier", "accessibility/magnifier", "zoom"],
    ["Contrast themes", "accessibility/contrast", "high contrast"],
    ["Color filters", "accessibility/colorfilters", "colour blind"],
    ["Narrator", "accessibility/narrator", "read aloud"],
    ["Captions", "accessibility/captions", "subtitles live"],
    ["Mouse pointer", "accessibility/pointer", "size"],
    ["Keyboard", "accessibility/keyboard", "sticky keys on-screen"],
    ["Privacy & security", "privacy", "windows security firewall"],
    ["Camera", "privacy/camera", "permission"],
    ["Microphone", "privacy/microphone", "permission"],
    ["Location", "privacy/location", "permission"],
    ["Windows Update", "update", "updates restart pause"]
  ];
  var SAYINGS = ["Hello from Moonlight Cinema.", "The film starts at eight o'clock.", "Please order more popcorn."];
  var KEY_ROW = [["Win", "win"], ["Win+E", "win+e"], ["Win+D", "win+d"], ["Win+I", "win+i"], ["Win+L", "win+l"], ["Win+V", "win+v"], ["Win+A", "win+a"],
    ["Win+N", "win+n"], ["Win+Tab", "win+tab"], ["Win+Z", "win+z"], ["Win+Shift+S", "win+shift+s"], ["Win+Left", "win+left"], ["Win+Right", "win+right"],
    ["Win+Up", "win+up"], ["Win+Down", "win+down"], ["Win+Ctrl+D", "win+ctrl+d"], ["Win+Ctrl+Left", "win+ctrl+left"], ["Win+Ctrl+Right", "win+ctrl+right"], ["Win+Ctrl+F4", "win+ctrl+f4"],
    ["Win+S", "win+s"], ["Win+P", "win+p"], ["Win+H", "win+h"], ["Win + Plus", "win+plus"], ["Win+Esc", "win+esc"], ["Win+Ctrl+Enter", "win+ctrl+enter"], ["Alt+Tab", "alt+tab"], ["Alt+F4", "alt+f4"], ["PrtScn", "prtscn"], ["Ctrl+Shift+Esc", "ctrl+shift+esc"]];
  var NOW_TIME = "15:40", NOW_DATE = "12/10/2026", LONG_DATE = "Monday 12 October";

  /* ---------- 3. The desktop ---------- */

  var shellCount = 0;

  function makeShell(hooks) {
    var num = ++shellCount, pc = null, quiet = false;
    var desk = el("div", "win-desk");
    desk.tabIndex = -1;
    desk.setAttribute("role", "region");
    desk.setAttribute("aria-label", "Practice Windows 11 PC");

    var main = el("div", "win-main");
    var area = el("div", "win-area");
    var wall = el("div", "win-wall");
    var iconsBox = el("div", "win-icons");
    iconsBox.setAttribute("role", "listbox");
    iconsBox.setAttribute("aria-label", "Desktop icons");
    iconsBox.setAttribute("aria-multiselectable", "true");
    var winsBox = el("div", "win-wins");
    var ghost = el("div", "win-ghost");
    ghost.hidden = true;
    area.appendChild(wall); area.appendChild(iconsBox); area.appendChild(winsBox); area.appendChild(ghost);

    var bar = el("div", "win-bar");
    bar.setAttribute("role", "toolbar");
    bar.setAttribute("aria-label", "Taskbar");
    var barMain = el("div", "win-bar-main"), barApps = el("div", "win-bar-apps"), tray = el("div", "win-tray");
    var startBtn = iconButton("win-tb win-tb-start", "start", "Start", function () { if (flyIs("start")) { closeFly(); } else { userKey("win"); } });
    var searchBtn = iconButton("win-tb win-tb-search", "search", "Search", function () { if (flyIs("start")) { closeFly(); } else { openStart(true); } });
    var viewBtn = iconButton("win-tb win-tb-view", "taskview", "Task View", function () { if (flyIs("taskview")) { closeFly(); } else { openTaskView(); } });
    searchBtn.setAttribute("data-key", "~search"); viewBtn.setAttribute("data-key", "~view");
    barMain.appendChild(startBtn); barMain.appendChild(barApps);
    var usbBtn = iconButton("win-tb win-tb-usb", "usb", "Safely remove USB stick", function () {
      menu([{ label: "Eject USB stick", icon: "eject", fn: function () { if (act("usb_eject").ok) { toast("Safe to remove", "You can now take out the USB stick."); } } }], usbBtn);
    });
    var quickBtn = button("win-tb win-tb-quick", "", function () { togglePanel("quick"); });
    var clockBtn = button("win-tb win-tb-clock", "", function () { togglePanel("notices"); });
    var badge = el("span", "win-badge");
    var bell = el("span", "win-bell");
    var clockText = el("span", "win-clock");
    clockText.appendChild(el("span", "win-time", NOW_TIME));
    clockText.appendChild(el("span", "win-date", NOW_DATE));
    clockBtn.appendChild(clockText); clockBtn.appendChild(bell); clockBtn.appendChild(badge);
    tray.appendChild(usbBtn); tray.appendChild(quickBtn); tray.appendChild(clockBtn);
    bar.appendChild(barMain); bar.appendChild(tray);
    var peek = button("win-peek", "", function () { desk.classList.toggle("is-peek"); });
    peek.setAttribute("aria-label", "Show the taskbar");
    main.appendChild(area); main.appendChild(bar); main.appendChild(peek);

    var screen = el("div", "win-power");
    var cover = el("div", "win-cover");   // Restarting, Shutting down
    cover.hidden = true;
    var layer = el("div", "win-layer");
    var toasts = el("div", "win-toasts");
    toasts.setAttribute("aria-hidden", "true");
    var live = el("div", "win-live");
    live.setAttribute("aria-live", "polite");
    desk.appendChild(main); desk.appendChild(screen); desk.appendChild(layer); desk.appendChild(toasts); desk.appendChild(cover); desk.appendChild(live);

    /* ---- ui ---- */
    var ui = {
      pc: null, root: desk, el: el, icon: icon, button: button, act: act, menu: menu, dialog: dialog, toast: toast, onMenu: onMenu,
      announce: announce, openFile: openFile, fileIcon: fileIcon, fileName: fileName, appName: appName,
      appIcon: function (id) { return appIcon(id, pc.s); }, showPanel: showPanel, closeAll: function () { closeMenu(); closeFly(); }
    };
    Object.defineProperty(ui, "touch", { get: function () { return TOUCH; } });
    Object.defineProperty(ui, "phone", { get: function () { return desk.classList.contains("is-narrow"); } });

    function announce(text) { live.textContent = ""; G.setTimeout(function () { live.textContent = text; }, 30); }
    function act(name, args) {
      var r = pc.act(name, args);
      hooks.message(r.ok ? "" : r.message);
      if (!r.ok) { announce(r.message); render(); }
      return r;
    }
    // Every way to close a window comes here: an app with unsaved work can ask first (def.beforeClose gives false)
    function closeWin(args) {
      var v = views[args.id], w = pc.s.wins.filter(function (x) { return x.id === args.id; })[0], def = w && APPS[w.app];
      if (def && def.beforeClose && v) {
        closeMenu(); closeFly();
        if (def.beforeClose(w, v.body, ui) === false) { return; }
      }
      act("close", args);
    }
    function toast(title, text) {
      var t = el("div", "win-toast");
      t.appendChild(el("strong", "", title));
      if (text) { t.appendChild(el("span", "", text)); }
      toasts.appendChild(t);
      while (toasts.children.length > 3) { toasts.removeChild(toasts.firstChild); }
      announce(title + ". " + (text || ""));
      G.setTimeout(function () { if (t.parentNode) { t.parentNode.removeChild(t); } }, 4500);
    }
    function fileIcon(path) {
      var n = pc.s.fs[path], low = String(path).toLowerCase();
      if (n && n.d) { return SPECIAL[low] || "folder"; }
      if (n && n.zip) { return "file-zip"; }
      return EXT_ICONS[ext(path)] || "file-other";
    }
    function fileName(path) {
      var n = base(path), node = pc.s.fs[path], e = ext(path);
      return (node && node.d) || pc.s.set.file_ext || !e ? n : n.slice(0, -(e.length + 1));
    }
    function openFile(path) {
      var n = pc.s.fs[path], e = ext(path), app;
      if (!n) { return act("open", { app: "explorer", path: path }); }
      if (n.d || n.zip) { return act("open", { app: "explorer", path: path }); }
      app = pc.s.set["default_" + e];
      if (app) { return act("open", { app: app, path: path }); }
      if (e === "exe") { dialog({ title: base(path), text: "This is an installer. The practice PC does not run programs from files." }); }
      else { dialog({ title: base(path), text: "No app on this practice PC can open this kind of file." }); }
      return { ok: false };
    }

    /* ---- menus (right-click, long press, Shift+F10) ---- */
    function pointOf(node) { var r = node.getBoundingClientRect(); return { x: r.left + Math.min(24, r.width / 2), y: r.top + Math.min(24, r.height / 2) }; }
    var menuHeld = false;   // true while the finger that opened a menu is still down: letting go must not choose the item under it
    function holdMenu() {
      menuHeld = true;
      function up() { G.removeEventListener("pointerup", up, true); G.removeEventListener("pointercancel", up, true); G.setTimeout(function () { menuHeld = false; }, 60); }
      G.addEventListener("pointerup", up, true); G.addEventListener("pointercancel", up, true);
    }
    function onMenu(node, fn) {
      var timer = null, held = 0, x = 0, y = 0;
      function stop() { if (timer) { G.clearTimeout(timer); timer = null; } }
      node.addEventListener("contextmenu", function (e) {
        e.preventDefault(); e.stopPropagation();
        stop();
        if (Date.now() - held < 900) { return; }
        if (e.pointerType === "touch") { held = Date.now(); }
        fn(e.clientX || e.clientY ? { x: e.clientX, y: e.clientY } : pointOf(node), e);
      });
      node.addEventListener("keydown", function (e) {
        if ((e.shiftKey && e.key === "F10") || e.key === "ContextMenu") { e.preventDefault(); e.stopPropagation(); fn(pointOf(e.target), e); }
      });
      node.addEventListener("pointerdown", function (e) {
        held = 0;
        if (e.pointerType === "mouse" || e.winMenu) { return; }
        e.winMenu = true;
        x = e.clientX; y = e.clientY;
        stop();
        timer = G.setTimeout(function () { timer = null; held = Date.now(); holdMenu(); fn({ x: x, y: y }, e); }, 550);
      });
      node.addEventListener("pointermove", function (e) { if (timer && Math.abs(e.clientX - x) + Math.abs(e.clientY - y) > 10) { stop(); } });
      node.addEventListener("pointerup", stop);
      node.addEventListener("pointercancel", stop);
      node.addEventListener("click", function (e) { if (held && Date.now() - held < 900) { e.stopImmediatePropagation(); e.preventDefault(); } }, true);
    }

    var openMenu = null;
    function closeMenu(back) {
      if (!openMenu) { return; }
      var m = openMenu;
      openMenu = null;
      var had = m.node.contains(DOC.activeElement);
      layer.removeChild(m.node);
      if (back || had) { focus(m.from && m.from.isConnected ? m.from : desk); }
    }
    function fit(node, x, y) {   // x, y: client coordinates; keeps the box inside the desktop
      var d = desk.getBoundingClientRect(), w = node.offsetWidth, h = node.offsetHeight;
      node.style.left = Math.max(4, Math.min(x - d.left, d.width - w - 4)) + "px";
      node.style.top = Math.max(4, Math.min(y - d.top, d.height - h - 4)) + "px";
    }
    function menu(items, at) {
      var from = DOC.activeElement && desk.contains(DOC.activeElement) ? DOC.activeElement : null, point;
      if (at && at.nodeType) {
        var r = at.getBoundingClientRect();
        point = { x: r.left, y: r.bottom };
        if (r.bottom > desk.getBoundingClientRect().bottom - 120) { point = { x: r.left, y: r.top - 8, up: true }; }
        from = at;
      } else { point = at || pointOf(desk); }
      closeMenu();
      var node = el("div", "win-menu");
      node.setAttribute("role", "menu");
      var stack = [];
      function place() { fit(node, point.x, point.up ? point.y - node.offsetHeight : point.y); }
      function draw(list, title) {
        empty(node);
        if (stack.length) { row({ label: "Back", icon: "back", back: true }); node.appendChild(el("div", "win-menu-sep")); node.setAttribute("aria-label", title); }
        list.forEach(function (it) { if (!it) { return; } if (it.sep) { node.appendChild(el("div", "win-menu-sep")); } else { row(it); } });
        place();
        var first = node.querySelector("button:not([aria-disabled='true'])" + (stack.length ? ":nth-of-type(2)" : ""));
        focus(first || node.querySelector("button"));
        function row(it) {
          var b = button("win-menu-item", "", function () {
            if (it.off || menuHeld) { return; }
            if (it.back) { var prev = stack.pop(); draw(prev.list, prev.title); return; }
            if (it.items) { stack.push({ list: list, title: title }); draw(it.items, it.label); return; }
            closeMenu(true);
            if (it.fn) { it.fn(); }
          });
          b.setAttribute("role", it.checked !== undefined ? "menuitemcheckbox" : "menuitem");
          if (it.checked !== undefined) { b.setAttribute("aria-checked", String(!!it.checked)); }
          if (it.off) { b.setAttribute("aria-disabled", "true"); }
          if (it.items) { b.setAttribute("aria-haspopup", "menu"); }
          b.appendChild(it.checked ? icon("check") : it.icon ? icon(it.icon) : el("span", "win-ico"));
          b.appendChild(el("span", "win-lab", it.label));
          if (it.key) { b.appendChild(el("span", "win-menu-key", it.key)); }
          if (it.items) { b.appendChild(icon("chevron-right")); }
          node.appendChild(b);
        }
      }
      node.addEventListener("keydown", function (e) {
        var all = Array.prototype.slice.call(node.querySelectorAll("button")), i = all.indexOf(DOC.activeElement), to = null;
        if (e.key === "ArrowDown") { to = all[(i + 1) % all.length]; }
        else if (e.key === "ArrowUp") { to = all[(i + all.length - 1) % all.length]; }
        else if (e.key === "Home") { to = all[0]; }
        else if (e.key === "End") { to = all[all.length - 1]; }
        else if (e.key === "ArrowRight" && all[i] && all[i].getAttribute("aria-haspopup")) { all[i].click(); }
        else if ((e.key === "ArrowLeft" || e.key === "Escape") && stack.length) { var prev = stack.pop(); draw(prev.list, prev.title); }
        else if (e.key === "Escape" || e.key === "Tab") { closeMenu(true); }
        else { return; }
        e.preventDefault(); e.stopPropagation();
        focus(to);
      });
      node.addEventListener("contextmenu", function (e) { e.preventDefault(); });
      layer.appendChild(node);
      openMenu = { node: node, from: from };
      draw(items, "");
    }

    /* ---- dialogs ---- */
    var openDialog = null;
    function dialog(o) {
      if (openDialog) { openDialog.close(); }
      closeMenu();
      var from = DOC.activeElement && desk.contains(DOC.activeElement) ? DOC.activeElement : null;
      var back = el("div", "win-modal"), box = el("div", "win-dialog"), input = null, radios = [];
      box.setAttribute("role", "dialog");
      box.setAttribute("aria-modal", "true");
      var title = el("h2", "win-dialog-title", o.title || "");
      title.id = "win-dlg-" + num + "-title";
      box.setAttribute("aria-labelledby", title.id);
      box.appendChild(title);
      if (o.text) { box.appendChild(el("p", "win-dialog-text", o.text)); }
      if (o.node) { box.appendChild(o.node); }
      if (o.input !== undefined && o.input !== false) {
        input = el("input", "win-input");
        input.type = "text";
        input.autocomplete = "off";
        input.value = o.input === true ? "" : String(o.input);
        input.setAttribute("aria-label", o.title || "Text");
        box.appendChild(input);
      }
      if (o.choices) {
        var group = el("div", "win-choices");
        group.setAttribute("role", "radiogroup");
        o.choices.forEach(function (c, i) {
          var v = typeof c === "string" ? { value: c, label: c } : c, lab = el("label", "win-choice"), r = el("input");
          r.type = "radio"; r.name = "win-choice-" + num; r.value = v.value; r.checked = i === 0;
          lab.appendChild(r); lab.appendChild(el("span", "", v.label)); group.appendChild(lab);
          radios.push(r);
        });
        box.appendChild(group);
      }
      var row = el("div", "win-dialog-buttons"), buttons = o.buttons || [{ label: "OK", main: true }], mainBtn = null;
      function value() {
        if (input) { return input.value; }
        var hit = radios.filter(function (r) { return r.checked; })[0];
        return hit ? hit.value : undefined;
      }
      var handle = {
        el: box,
        close: function () {
          if (openDialog !== handle) { return; }
          openDialog = null;
          var had = back.contains(DOC.activeElement);
          layer.removeChild(back);
          if (had) { focus(from && from.isConnected ? from : desk); }
        }
      };
      buttons.forEach(function (b) {
        var btn = button("win-btn" + (b.main ? " win-btn--main" : ""), b.label, function () {
          var v = value();
          if (b.fn && b.fn(v) === false) { return; }
          handle.close();
        });
        if (b.main) { mainBtn = btn; }
        row.appendChild(btn);
      });
      box.appendChild(row);
      box.addEventListener("keydown", function (e) {
        if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); handle.close(); }
        else if (e.key === "Enter" && e.target.tagName === "INPUT" && mainBtn) { e.preventDefault(); e.stopPropagation(); mainBtn.click(); }
        else if (e.key === "Tab") {
          var all = box.querySelectorAll("button, input, select, textarea, [tabindex]:not([tabindex='-1'])"), first = all[0], last = all[all.length - 1];
          if (e.shiftKey && DOC.activeElement === first) { e.preventDefault(); focus(last); }
          else if (!e.shiftKey && DOC.activeElement === last) { e.preventDefault(); focus(first); }
        }
      });
      back.appendChild(box);
      layer.appendChild(back);
      openDialog = handle;
      focus(input || mainBtn || row.firstChild);
      if (input) { input.select(); }
      return handle;
    }

    /* ---- flyouts: Start, panels, Task View and so on. Only one at a time ---- */
    var fly = null;
    function flyIs(name) { return !!fly && fly.name === name; }
    function closeFly() {
      if (!fly) { return; }
      var f = fly;
      fly = null;
      var had = f.node.contains(DOC.activeElement);
      layer.removeChild(f.node);
      if (f.opener) { f.opener.setAttribute("aria-expanded", "false"); }
      if (had) { focus(f.opener && f.opener.isConnected ? f.opener : desk); }
    }
    function openFly(name, cls, label, opener) {
      closeMenu(); closeFly();
      var node = el("div", "win-fly " + cls);
      node.setAttribute("role", "dialog");
      node.setAttribute("aria-label", label);
      node.tabIndex = -1;
      node.addEventListener("keydown", function (e) {
        if (e.key === "Escape" && !e.defaultPrevented) { e.preventDefault(); e.stopPropagation(); var o = fly && fly.opener; closeFly(); focus(o || desk); }
      });
      layer.appendChild(node);
      fly = { name: name, node: node, opener: opener || null, update: null };
      if (opener) { opener.setAttribute("aria-expanded", "true"); }
      return fly;
    }
    /* Rebuild a part and keep the focus on the thing with the same data-key */
    function rebuild(box, fill) {
      var a = DOC.activeElement, key = a && box.contains(a) ? a.getAttribute("data-key") : null, had = a && box.contains(a), top = box.scrollTop;
      empty(box);
      fill();
      box.scrollTop = top;
      if (had) {
        var hit = key === null ? null : Array.prototype.filter.call(box.querySelectorAll("[data-key]"), function (n) { return n.getAttribute("data-key") === key; })[0];
        focus(hit || box.querySelector("button") || box.closest(".win-fly") || desk);
      }
    }
    function keyed(node, key) { node.setAttribute("data-key", key); return node; }

    function showPanel(id) {
      var opener = id === "quick" ? quickBtn : clockBtn, def = PANELS[id];
      var f = openFly(id, "win-panel win-panel--" + id, id === "quick" ? "Quick settings" : "Notifications and calendar", opener);
      var body = el("div", "win-panel-body");
      f.node.appendChild(body);
      if (def) {
        def.make(body, ui);
        f.update = function () { if (def.update) { def.update(body, ui); } };
        f.update();
      } else { body.appendChild(el("p", "win-empty", "This panel is not on the practice PC.")); }
      focus(body.querySelector("button, input, [tabindex]") || f.node);
    }
    function togglePanel(id) { if (flyIs(id)) { closeFly(); } else { showPanel(id); } }

    /* ---- power screens ---- */
    var shownPower = null, pinBox = null;
    function powerMenu(at) {
      menu([
        { label: "Lock", icon: "lock", off: pc.s.power !== "on", fn: function () { act("lock"); } },
        { label: "Sleep", icon: "sleep", fn: function () { act("sleep"); } },
        { label: "Shut down", icon: "power", fn: function () { act("shutdown"); } },
        { label: "Restart", icon: "restart", fn: function () { act("restart"); } }
      ], at);
    }
    function renderPower() {
      var p = pc.s.power, key = p + "|" + pc.s.set.lock_picture;
      main.hidden = p !== "on";
      screen.hidden = p === "on";
      if (p === "on") { shownPower = null; empty(screen); pinBox = null; return; }
      if (key === shownPower) { return; }
      var had = desk.contains(DOC.activeElement);
      shownPower = key;
      closeFly(); closeMenu();
      if (openDialog) { openDialog.close(); }
      empty(screen);
      pinBox = null;
      screen.className = "win-power win-power--" + p;
      var first = null;
      if (p === "off") {
        screen.appendChild(el("p", "win-power-note", "The PC is off."));
        first = labelled("win-power-btn", "power", "Power", function () { act("power_on"); });
        screen.appendChild(first);
      } else if (p === "sleep") {
        first = button("win-power-wake", "The PC is asleep. Click or press a key to wake it.", function () { act("wake"); });
        screen.appendChild(first);
      } else {
        var pic = el("div", "win-power-pic");
        pic.innerHTML = (G.WinBackgrounds || {})[pc.s.set.lock_picture] || "";
        screen.appendChild(pic);
        if (p === "lock") {
          first = button("win-lock", "", function () { act("unlock"); });
          first.appendChild(el("span", "win-lock-time", NOW_TIME));
          first.appendChild(el("span", "win-lock-date", LONG_DATE));
          first.appendChild(el("span", "win-lock-hint", "Click, swipe up or press a key to sign in"));
          var y0 = null;
          first.addEventListener("pointerdown", function (e) { y0 = e.clientY; });
          first.addEventListener("pointerup", function (e) { if (y0 !== null && y0 - e.clientY > 40) { act("unlock"); } y0 = null; });
          screen.appendChild(first);
        } else {
          var box = el("form", "win-signin");
          box.noValidate = true;
          var face = el("span", "win-face"); face.appendChild(icon("person"));
          box.appendChild(face);
          box.appendChild(el("h2", "win-signin-name", pc.s.user));
          var row = el("div", "win-signin-row");
          pinBox = el("input", "win-input win-pin");
          pinBox.type = "text"; pinBox.inputMode = "numeric"; pinBox.autocomplete = "off"; pinBox.maxLength = 12;
          pinBox.setAttribute("aria-label", "PIN");
          pinBox.placeholder = "PIN";
          var go = iconButton("win-btn win-btn--main", "forward", "Sign in");
          go.type = "submit";
          row.appendChild(pinBox); row.appendChild(go);
          box.appendChild(row);
          var err = el("p", "win-signin-msg");
          box.appendChild(err);
          box.appendChild(el("p", "win-signin-hint", "Practice PIN: " + pc.s.pin));
          var trySign = function () {
            var r = act("signin", { pin: pinBox.value });
            if (!r.ok) { err.textContent = r.message; pinBox.value = ""; focus(pinBox); }
          };
          box.addEventListener("submit", function (e) { e.preventDefault(); trySign(); });
          pinBox.addEventListener("input", function () { err.textContent = ""; if (pinBox.value === pc.s.pin) { trySign(); } });
          screen.appendChild(box);
          first = pinBox;
        }
        var pw = iconButton("win-power-corner", "power", "Power options", function () { powerMenu(pw); });
        screen.appendChild(pw);
      }
      if (had && !(TOUCH && first === pinBox)) { focus(first); }
      else if (had) { focus(desk); }
    }
    screen.addEventListener("keydown", function (e) {
      if (e.ctrlKey || e.metaKey || e.altKey || ["Tab", "Shift", "Escape"].indexOf(e.key) >= 0) { return; }
      if (pc.s.power === "lock" && !e.target.classList.contains("win-power-corner")) { e.preventDefault(); e.stopPropagation(); act("unlock"); }
      else if (pc.s.power === "sleep") { e.preventDefault(); e.stopPropagation(); act("wake"); }
    });
    var coverTimer = null;
    function showCover(text) {
      empty(cover);
      cover.appendChild(el("span", "win-spin"));
      cover.appendChild(el("p", "", text));
      cover.hidden = false;
      announce(text);
      if (coverTimer) { G.clearTimeout(coverTimer); }
      coverTimer = G.setTimeout(function () { cover.hidden = true; }, REDUCE ? 500 : 1400);
    }

    /* ---- desktop icons ---- */
    var selected = [], iconSig = "", renaming = null, lastTap = "";
    function deskItems() {
      var s = pc.s, files = children(s, "Desktop");
      files.sort(function (a, b) {
        var na = s.fs[a], nb = s.fs[b];
        if (deskSort === "size") { return (na.kb || 0) - (nb.kb || 0); }
        if (deskSort === "date") { return String(nb.date).localeCompare(String(na.date)); }
        if (!!na.d !== !!nb.d) { return na.d ? -1 : 1; }
        if (deskSort === "type" && ext(a) !== ext(b)) { return ext(a).localeCompare(ext(b)); }
        return base(a).localeCompare(base(b));
      });
      return [{ id: "app:bin", name: "Recycle Bin", icon: s.bin.length ? "bin-full" : "bin-empty" }, { id: "app:explorer", name: "File Explorer", icon: "explorer" }]
        .concat(files.map(function (p) { return { id: p, name: fileName(p), icon: fileIcon(p), file: true }; }));
    }
    function iconNodes() { return Array.prototype.slice.call(iconsBox.children); }
    function paintSelection() {
      var nodes = iconNodes(), tabbed = false;
      nodes.forEach(function (n) {
        var on = selected.indexOf(n.getAttribute("data-id")) >= 0;
        n.setAttribute("aria-selected", String(on));
        n.tabIndex = -1;
        if (on && !tabbed) { n.tabIndex = 0; tabbed = true; }
      });
      if (!tabbed && nodes[0]) { nodes[0].tabIndex = 0; }
    }
    function selectIcon(id, add) {
      if (add) { var i = selected.indexOf(id); if (i >= 0) { selected.splice(i, 1); } else { selected.push(id); } }
      else { selected = id ? [id] : []; }
      paintSelection();
    }
    function selectedFiles() { return selected.filter(function (id) { return pc.s.fs[id]; }); }
    function openIcon(id) { if (id.indexOf("app:") === 0) { act("open", { app: id.slice(4) }); } else { openFile(id); } }
    function deleteSelected() { var f = selectedFiles(); if (f.length) { act("delete", { paths: f }); } }
    function startRename(path) {
      var node = iconNodes().filter(function (n) { return n.getAttribute("data-id") === path; })[0];
      if (!node) { return; }
      var input = el("input", "win-input win-rename"), done = false, was = fileName(path);
      input.value = was; input.autocomplete = "off"; input.spellcheck = false;
      input.setAttribute("aria-label", "New name for " + was);
      renaming = input;
      node.replaceChild(input, node.lastChild);
      focus(input);
      var dot = was.lastIndexOf(".");
      input.setSelectionRange(0, dot > 0 && !pc.s.fs[path].d ? dot : was.length);
      function finish(save, back) {
        if (done) { return; }
        done = true; renaming = null;
        var to = input.value, dir = path.slice(0, path.length - base(path).length), r = null;
        iconSig = "";
        if (save && to && to !== was && pc.s.fs[path]) {
          r = act("rename", { path: path, to: to });
          if (r.ok) {
            var names = children(pc.s, "Desktop");
            var hit = names.filter(function (k) { return k.toLowerCase() === (dir + to).toLowerCase() || k.toLowerCase().indexOf((dir + to).toLowerCase() + ".") === 0; })[0];
            selected = hit ? [hit] : [];
          }
        }
        if (!r || !r.ok) { renderIcons(); }
        paintSelection();
        if (back) { focus(iconsBox.querySelector("[tabindex='0']")); }
      }
      input.addEventListener("keydown", function (e) {
        e.stopPropagation();
        if (e.key === "Enter") { e.preventDefault(); finish(true, true); }
        else if (e.key === "Escape") { e.preventDefault(); finish(false, true); }
      });
      input.addEventListener("blur", function () { finish(true, false); });
      ["click", "dblclick", "pointerdown"].forEach(function (t) { input.addEventListener(t, function (e) { e.stopPropagation(); }); });
    }
    function newOnDesktop(folder) {
      var name = folder ? "New folder" : "New Text Document", tail = folder ? "" : ".txt", i = 2, path = "Desktop/" + name + tail;
      var taken = children(pc.s, "Desktop").map(function (k) { return k.toLowerCase(); });
      while (taken.indexOf(path.toLowerCase()) >= 0) { path = "Desktop/" + name + " (" + i + ")" + tail; i++; }
      if (act(folder ? "mkdir" : "new_file", { path: path }).ok) { selectIcon(path); startRename(path); }
    }
    function iconMenu(id, at) {
      var items;
      if (selected.indexOf(id) < 0) { selectIcon(id); }
      if (id === "app:bin") {
        items = [{ label: "Open", icon: "open", fn: function () { openIcon(id); } },
          { label: "Empty Recycle Bin", icon: "delete", off: !pc.s.bin.length, fn: function () {
            dialog({ title: "Empty Recycle Bin", text: "Delete everything in the Recycle Bin for good? You cannot get it back.",
              buttons: [{ label: "Yes", main: true, fn: function () { act("bin_empty"); } }, { label: "No" }] });
          } }];
      } else if (id === "app:explorer") {
        items = [{ label: "Open", icon: "open", fn: function () { openIcon(id); } }];
      } else {
        items = [
          { label: "Open", icon: "open", key: "Enter", fn: function () { openIcon(id); } },
          { sep: true },
          { label: "Cut", icon: "cut", key: "Ctrl+X", fn: function () { act("file_cut", { paths: selectedFiles() }); } },
          { label: "Copy", icon: "copy", key: "Ctrl+C", fn: function () { act("file_copy", { paths: selectedFiles() }); } },
          { label: "Rename", icon: "rename", key: "F2", fn: function () { startRename(id); } },
          { label: "Delete", icon: "delete", key: "Delete", fn: deleteSelected }
        ];
        Object.keys(APPS).forEach(function (a) {   // apps may add their own items for a file
          var more = a !== "explorer" && APPS[a].menuFor ? APPS[a].menuFor(id, ui) : null;
          if (more && more.length) { items = items.concat([{ sep: true }], more); }
        });
      }
      menu(items, at);
    }
    function deskMenu(at) {
      function choose(kind, v) { return function () { if (kind === "view") { deskView = v; } else { deskSort = v; } iconSig = ""; renderIcons(); }; }
      function opt(kind, v, label) { return { label: label, checked: (kind === "view" ? deskView : deskSort) === v, fn: choose(kind, v) }; }
      var files = pc.s.clip.now && pc.s.clip.now.files;
      menu([
        { label: "View", icon: "view", items: [opt("view", "large", "Large icons"), opt("view", "medium", "Medium icons"), opt("view", "small", "Small icons")] },
        { label: "Sort by", icon: "sort", items: [opt("sort", "name", "Name"), opt("sort", "size", "Size"), opt("sort", "type", "Item type"), opt("sort", "date", "Date modified")] },
        { label: "Paste", icon: "paste", key: "Ctrl+V", off: !files, fn: function () { act("file_paste", { to: "Desktop" }); } },
        { label: "New", icon: "plus", items: [{ label: "Folder", icon: "folder", fn: function () { newOnDesktop(true); } }, { label: "Text Document", icon: "file-text", fn: function () { newOnDesktop(false); } }] },
        { sep: true },
        { label: "Display settings", icon: "screen", fn: function () { act("open", { app: "settings", page: "system/display" }); } },
        { label: "Personalize", icon: "palette", fn: function () { act("open", { app: "settings", page: "personalisation" }); } }
      ], at);
    }
    function renderIcons() {
      if (renaming) { return; }
      var items = deskItems(), sig = deskView + JSON.stringify(items);
      iconsBox.className = "win-icons win-icons--" + deskView;
      if (sig === iconSig) { return; }
      iconSig = sig;
      var a = DOC.activeElement, had = a && iconsBox.contains(a), key = had ? a.getAttribute("data-id") : null;
      empty(iconsBox);
      selected = selected.filter(function (id) { return items.some(function (i) { return i.id === id; }); });
      items.forEach(function (it) {
        var n = el("div", "win-icon");
        n.setAttribute("role", "option");
        n.setAttribute("data-id", it.id);
        n.appendChild(icon(it.icon));
        n.appendChild(el("span", "win-icon-name", it.name));
        var type = "mouse", was = false;
        n.addEventListener("pointerdown", function (e) { type = e.pointerType || "mouse"; was = selected.length === 1 && selected[0] === it.id && lastTap === it.id; });
        n.addEventListener("click", function (e) {
          selectIcon(it.id, e.ctrlKey || e.metaKey);
          focus(n);
          if (type !== "mouse") { if (was) { lastTap = ""; openIcon(it.id); } else { lastTap = it.id; } }
        });
        n.addEventListener("dblclick", function () { if (type === "mouse") { openIcon(it.id); } });
        onMenu(n, function (at) { iconMenu(it.id, at); });
        iconsBox.appendChild(n);
      });
      paintSelection();
      if (had) { focus(iconNodes().filter(function (n) { return n.getAttribute("data-id") === key; })[0] || iconsBox.querySelector("[tabindex='0']")); }
    }
    iconsBox.addEventListener("keydown", function (e) {
      var nodes = iconNodes(), i = nodes.indexOf(e.target), k = e.key.toLowerCase(), ctrl = e.ctrlKey || e.metaKey, id, to = null;
      if (i < 0) { return; }
      id = e.target.getAttribute("data-id");
      if (e.key === "Enter") { openIcon(id); }
      else if (e.key === " ") { selectIcon(id, ctrl); }
      else if (e.key === "ArrowDown") { to = nodes[Math.min(nodes.length - 1, i + 1)]; }
      else if (e.key === "ArrowUp") { to = nodes[Math.max(0, i - 1)]; }
      else if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
        var step = e.key === "ArrowRight" ? 1 : -1, me = e.target.offsetTop, col = e.target.offsetLeft;
        to = nodes.filter(function (n) { return Math.abs(n.offsetTop - me) < 8 && (n.offsetLeft - col) * step > 0; })[step > 0 ? 0 : 0];
        if (step < 0) { var left = nodes.filter(function (n) { return Math.abs(n.offsetTop - me) < 8 && n.offsetLeft < col; }); to = left[left.length - 1]; }
      }
      else if (e.key === "Delete") { if (selected.indexOf(id) < 0) { selectIcon(id); } deleteSelected(); }
      else if (e.key === "F2") { if (pc.s.fs[id]) { selectIcon(id); startRename(id); } }
      else if (ctrl && k === "a") { selected = nodes.map(function (n) { return n.getAttribute("data-id"); }); paintSelection(); }
      else if (ctrl && (k === "c" || k === "x")) { if (selected.indexOf(id) < 0) { selectIcon(id); } if (selectedFiles().length) { act(k === "c" ? "file_copy" : "file_cut", { paths: selectedFiles() }); } }
      else if (ctrl && k === "v") { act("file_paste", { to: "Desktop" }); }
      else if (ctrl && k === "z") { act("file_undo"); }
      else { return; }
      e.preventDefault(); e.stopPropagation();
      if (to) { selectIcon(to.getAttribute("data-id")); focus(to); }
    });
    area.addEventListener("click", function (e) { if (e.target === iconsBox || e.target === winsBox || e.target === area) { selectIcon(null); } });
    onMenu(area, function (at, e) {
      var t = e.target;
      if (t !== iconsBox && t !== winsBox && t !== area) { return; }
      selectIcon(null); deskMenu(at);
    });

    /* ---- windows ---- */
    var views = {};   // window id -> {node, body, ...}
    var moving = null;   // Move or Size with the arrow keys
    function winById(id) { return pc.s.wins.filter(function (w) { return String(w.id) === String(id); })[0]; }
    function onThisDesk() { return pc.s.wins.filter(function (w) { return w.desk === pc.s.desk; }); }
    function frontWin() { var a = onThisDesk().filter(function (w) { return w.state !== "min"; }); return a[a.length - 1] || null; }
    function stuck(app) { return pc.s.run.some(function (r) { return r.app === app && r.stuck; }); }
    function titleOf(w) {
      var def = APPS[w.app], t;
      if (def && typeof def.title === "function") { t = def.title(w, ui); }
      else if (w.app === "notepad") { t = (w.data.path ? base(w.data.path) : "Untitled") + " - Notepad"; }
      else if (w.app === "explorer" && w.data.tabs) { t = base(w.data.tabs[w.data.tab]) + " - File Explorer"; }
      else { t = (def && def.title) || appName(w.app); }
      return t + (stuck(w.app) ? " (Not responding)" : "");
    }
    function focusWin(w) {
      var v = w && views[w.id];
      if (!v) { return; }
      var def = APPS[w.app];
      if (def && def.focus) { def.focus(w, v.body, ui); }
      if (!v.node.contains(DOC.activeElement)) { focus(v.node); }
    }
    function toggleMax(id) {
      var w = winById(id);
      if (!w) { return; }
      if (w.state === "max" || w.snap) { act("restore", { id: id, app: w.app }); if (winById(id) && winById(id).snap) { act("snap", { id: id, app: w.app, to: null }); } }
      else { act("max", { id: id, app: w.app }); }
    }
    function snap(id, to, assist) {
      var w = winById(id);
      if (!w) { return; }
      var r = act("snap", { id: id, app: w.app, to: to });
      if (r.ok) {
        focusWin(winById(id));
        if (assist !== false && SIDES.indexOf(to) >= 0) { snapAssist(id); }
      }
    }
    function moveToDesk(id) {
      var w = winById(id);
      return pc.s.desks.map(function (name, i) {
        return { label: name, checked: w.desk === i, off: w.desk === i, fn: function () { if (act("desk_move", { id: id, app: w.app, n: i }).ok) { announce("Window moved to " + name); } } };
      });
    }
    function titleMenu(id, at) {
      var w = winById(id), narrow = ui.phone;
      if (!w) { return; }
      var snaps = SIDES.map(function (to) { return { label: "Snap to " + SNAP_NAMES[to], fn: function () { snap(id, to); } }; });
      var items = [
        { label: "Restore", icon: "restore", off: w.state !== "max" && !w.snap, fn: function () { toggleMax(id); } },
        { label: "Move", off: narrow || w.state === "max", fn: function () { startMove(id, "move"); } },
        { label: "Size", off: narrow || w.state === "max", fn: function () { startMove(id, "size"); } },
        { label: "Minimize", icon: "minimise", fn: function () { act("min", { id: id, app: w.app }); } },
        { label: "Maximize", icon: "maximise", off: w.state === "max", fn: function () { act("max", { id: id, app: w.app }); } },
        { label: "Snap layouts", icon: "snap", items: snaps },
        pc.s.desks.length > 1 ? { label: "Move to desktop", icon: "taskview", items: moveToDesk(id) } : null,
        { sep: true },
        { label: "Close", icon: "close", key: "Alt+F4", fn: function () { closeWin({ id: id, app: w.app }); } }
      ];
      menu(items, at);
    }
    function startMove(id, mode) {
      var w = winById(id), v = views[id], p = percentOf(v.node);
      endMove(false);
      var hint = el("div", "win-hint", (mode === "move" ? "Move" : "Size") + ": use the arrow keys. Enter keeps it, Esc cancels.");
      var ok = button("win-btn win-btn--main", "Done", function () { endMove(true); });
      hint.appendChild(ok);
      area.appendChild(hint);
      moving = { id: id, mode: mode, x: p.x, y: p.y, w: p.w, h: p.h, app: w.app, hint: hint, node: v.node };
      focus(v.node);
      announce(hint.textContent);
    }
    function endMove(keep) {
      if (!moving) { return; }
      var m = moving;
      moving = null;
      area.removeChild(m.hint);
      if (keep) { act("place", { id: m.id, app: m.app, x: m.x, y: m.y, w: m.w, h: m.h }); }
      render();
      focus(m.node);
    }
    function percentOf(node) {
      var a = area.getBoundingClientRect(), r = node.getBoundingClientRect();
      function pct(v, of) { return Math.round(v / of * 1000) / 10; }
      return { x: pct(r.left - a.left, a.width), y: pct(r.top - a.top, a.height), w: pct(r.width, a.width), h: pct(r.height, a.height) };
    }
    function zoneAt(x, y) {
      var a = area.getBoundingClientRect(), near = 14, corner = 56;
      var l = x - a.left < near, r = a.right - x < near, t = y - a.top < near, b = a.bottom - y < near;
      if ((l && y - a.top < corner) || (t && x - a.left < corner)) { return "tl"; }
      if ((r && y - a.top < corner) || (t && a.right - x < corner)) { return "tr"; }
      if ((l && a.bottom - y < corner) || (b && x - a.left < corner)) { return "bl"; }
      if ((r && a.bottom - y < corner) || (b && a.right - x < corner)) { return "br"; }
      return l ? "left" : r ? "right" : t ? "max" : null;
    }
    var ZONE_RECT = { left: [0, 0, 50, 100], right: [50, 0, 50, 100], tl: [0, 0, 50, 50], tr: [50, 0, 50, 50], bl: [0, 50, 50, 50], br: [50, 50, 50, 50], max: [0, 0, 100, 100] };
    function setRect(node, x, y, w, h) { node.style.left = x + "%"; node.style.top = y + "%"; node.style.width = w + "%"; node.style.height = h + "%"; }

    /* Drag to move (dir "move") or to resize (dir: n, s, e, w, ne...) */
    function dragStart(e, id, dir) {
      if (e.button > 0 || ui.phone) { return; }
      var v = views[id], w = winById(id);
      if (!v || !w) { return; }
      var sx = e.clientX, sy = e.clientY, a = area.getBoundingClientRect(), r = v.node.getBoundingClientRect(), started = false, zone = null, pid = e.pointerId;
      var box = { l: r.left - a.left, t: r.top - a.top, w: r.width, h: r.height }, now = box, target = e.currentTarget;
      function move(ev) {
        if (ev.pointerId !== pid) { return; }
        var dx = ev.clientX - sx, dy = ev.clientY - sy;
        if (!started) {
          if (Math.abs(dx) + Math.abs(dy) < 6) { return; }
          started = true;
          try { target.setPointerCapture(pid); } catch (err) { /* the window events still arrive */ }
          v.node.classList.add("is-dragging");
          if (dir === "move" && (w.state === "max" || w.snap)) {   // pull it off: smaller, under the pointer
            var nw = a.width * 0.6, nh = a.height * 0.7, share = (sx - r.left) / r.width;
            box = { l: sx - a.left - nw * share, t: r.top - a.top, w: nw, h: nh };
            v.node.classList.remove("is-max");
          }
        }
        ev.preventDefault();
        if (dir === "move") {
          now = { l: Math.max(60 - box.w, Math.min(a.width - 60, box.l + dx)), t: Math.max(0, Math.min(a.height - 36, box.t + dy)), w: box.w, h: box.h };
          zone = pc.s.set.snap ? zoneAt(ev.clientX, ev.clientY) : null;
          ghost.hidden = !zone;
          if (zone) { setRect.apply(null, [ghost].concat(ZONE_RECT[zone])); }
        } else {
          var l = box.l, t = box.t, ww = box.w, h = box.h, minW = 240, minH = 160;
          if (dir.indexOf("e") >= 0) { ww = Math.max(minW, Math.min(a.width - l, ww + dx)); }
          if (dir.indexOf("s") >= 0) { h = Math.max(minH, Math.min(a.height - t, h + dy)); }
          if (dir.indexOf("w") >= 0) { var nl = Math.max(0, Math.min(l + ww - minW, l + dx)); ww += l - nl; l = nl; }
          if (dir.indexOf("n") >= 0) { var nt = Math.max(0, Math.min(t + h - minH, t + dy)); h += t - nt; t = nt; }
          now = { l: l, t: t, w: ww, h: h };
        }
        setRect(v.node, now.l / a.width * 100, now.t / a.height * 100, now.w / a.width * 100, now.h / a.height * 100);
      }
      function up(ev) {
        if (ev.pointerId !== pid) { return; }
        G.removeEventListener("pointermove", move);
        G.removeEventListener("pointerup", up);
        G.removeEventListener("pointercancel", up);
        ghost.hidden = true;
        if (!started) { return; }
        v.node.classList.remove("is-dragging");
        v.pos = "";
        if (ev.type === "pointercancel") { render(); return; }
        if (zone === "max") { act("max", { id: id, app: w.app }); }
        else if (zone) { snap(id, zone); }
        else {
          act("place", { id: id, app: w.app, x: Math.round(now.l / a.width * 1000) / 10, y: Math.round(now.t / a.height * 1000) / 10,
            w: Math.round(now.w / a.width * 1000) / 10, h: Math.round(now.h / a.height * 1000) / 10 });
        }
        render();
      }
      G.addEventListener("pointermove", move);
      G.addEventListener("pointerup", up);
      G.addEventListener("pointercancel", up);
    }

    var hoverTimer = null, hoverOut = null;
    function makeView(w) {
      var id = w.id, app = w.app, v = { app: app, pos: "", made: false };
      var node = v.node = el("div", "win-window");
      node.tabIndex = -1;
      node.setAttribute("role", "dialog");
      node.setAttribute("data-app", app);
      var head = el("div", "win-title");
      var sys = iconButton("win-title-icon", appIcon(app, pc.s), "Window menu", function () { titleMenu(id, sys); });
      v.text = el("span", "win-title-text");
      var min = iconButton("win-cap win-cap-min", "minimise", "Minimize", function () { act("min", { id: id, app: app }); });
      v.max = iconButton("win-cap win-cap-max", "maximise", "Maximize", function () { closeSnap(); toggleMax(id); });
      var cls = iconButton("win-cap win-cap-close", "close", "Close", function () { act("close", { id: id, app: app }); });
      head.appendChild(sys); head.appendChild(v.text); head.appendChild(min); head.appendChild(v.max); head.appendChild(cls);
      v.body = el("div", "win-body");
      node.appendChild(head); node.appendChild(v.body);
      ["n", "s", "e", "w", "ne", "nw", "se", "sw"].forEach(function (dir) {
        var h = el("div", "win-size win-size--" + dir);
        h.setAttribute("aria-hidden", "true");
        h.addEventListener("pointerdown", function (e) { e.preventDefault(); dragStart(e, id, dir); });
        node.appendChild(h);
      });
      head.addEventListener("pointerdown", function (e) { if (!e.target.closest("button")) { dragStart(e, id, "move"); } });
      head.addEventListener("dblclick", function (e) { if (!e.target.closest("button") && !ui.phone) { toggleMax(id); } });
      onMenu(head, function (at) { titleMenu(id, at); });
      node.addEventListener("pointerdown", function (e) {
        if (e.target.closest(".win-cap")) { return; }
        var f = frontWin();
        if (!f || f.id !== id) { act("front", { id: id, app: app }); }
      }, true);
      node.addEventListener("focusin", function (e) {
        if (rendering) { return; }   // an app putting the focus back while it redraws never brings its window to the front
        var f = frontWin(), cur = winById(id);
        if (e.target !== node && cur && cur.state !== "min" && (!f || f.id !== id) && !e.target.closest(".win-cap")) { act("front", { id: id, app: app }); }
      });
      v.max.addEventListener("pointerenter", function (e) {
        if (e.pointerType !== "mouse") { return; }
        G.clearTimeout(hoverOut);
        hoverTimer = G.setTimeout(function () { snapLayouts(id, v.max, true); }, 500);
      });
      v.max.addEventListener("pointerleave", function () { G.clearTimeout(hoverTimer); closeSnapSoon(); });
      winsBox.appendChild(node);
      return v;
    }
    function closeSnap() { G.clearTimeout(hoverTimer); if (flyIs("snap")) { closeFly(); } }
    function closeSnapSoon() { G.clearTimeout(hoverOut); hoverOut = G.setTimeout(function () { if (flyIs("snap") && fly.hover) { closeFly(); } }, 400); }

    function snapLayouts(id, anchor, hover) {
      var w = winById(id), v = views[id];
      if (!w || !v) { return; }
      anchor = anchor || v.max;
      var f = openFly("snap", "win-snaps", "Snap layouts", null);
      f.hover = !!hover;
      f.node.appendChild(el("p", "win-fly-head", "Snap layouts"));
      var grid = el("div", "win-layouts");
      LAYOUTS.forEach(function (zones, n) {
        var box = el("div", "win-layout");
        zones.forEach(function (to) {
          var z = button("win-zone win-zone--" + to, "", function () { closeFly(); snap(id, to); });
          z.setAttribute("aria-label", "Layout " + (n + 1) + ": snap to " + SNAP_NAMES[to]);
          z.title = "Snap to " + SNAP_NAMES[to];
          z.setAttribute("data-to", to);
          box.appendChild(z);
        });
        grid.appendChild(box);
      });
      f.node.appendChild(grid);
      f.node.addEventListener("pointerenter", function () { G.clearTimeout(hoverOut); });
      f.node.addEventListener("pointerleave", closeSnapSoon);
      var r = anchor.getBoundingClientRect();
      fit(f.node, r.right - f.node.offsetWidth, r.bottom + 4);
      if (!hover) { focus(grid.querySelector("button")); }
    }

    function snapAssist(id) {
      var w = winById(id);
      if (!w || !w.snap) { return; }
      var others = onThisDesk(), used = {}, free = null;
      others.forEach(function (o) { if (o.id !== id && o.snap && o.state !== "min") { used[o.snap] = true; } });
      used[w.snap] = true;
      var order = w.snap === "left" ? ["right"] : w.snap === "right" ? ["left"] : ["tl", "tr", "bl", "br"];
      order.some(function (z) {
        var half = z.length === 2 ? (z.charAt(1) === "l" ? "left" : "right") : z;
        if (!used[z] && !used[half]) { free = z; return true; }
        return false;
      });
      var rest = others.filter(function (o) { return o.id !== id && !o.snap; });
      if (!free || !rest.length) { return; }
      var f = openFly("assist", "win-assist", "Snap Assist: choose a window for the " + SNAP_NAMES[free], null);
      f.node.appendChild(el("p", "win-fly-head", "Choose a window for the " + SNAP_NAMES[free]));
      rest.slice().reverse().forEach(function (o) {
        f.node.appendChild(labelled("win-assist-item", appIcon(o.app, pc.s), titleOf(o), function () { closeFly(); snap(o.id, free, free.length === 2); }));
      });
      f.node.appendChild(button("win-btn", "Skip", function () { closeFly(); focusWin(winById(id)); }));
      var rect = ZONE_RECT[free];
      if (ui.phone) { rect = free === "left" || free === "tl" || free === "tr" ? [0, 0, 100, 50] : [0, 50, 100, 50]; }
      var a = area.getBoundingClientRect(), d = desk.getBoundingClientRect();
      f.node.style.left = (a.left - d.left + a.width * rect[0] / 100 + 6) + "px";
      f.node.style.top = (a.top - d.top + a.height * rect[1] / 100 + 6) + "px";
      f.node.style.width = (a.width * rect[2] / 100 - 12) + "px";
      f.node.style.height = (a.height * rect[3] / 100 - 12) + "px";
      focus(f.node.querySelector("button"));
    }

    function geometry(w, v) {
      var def = APPS[w.app] || {}, a = { w: area.clientWidth, h: area.clientHeight };
      var x = w.x, y = w.y, ww = w.w, h = w.h;
      if (ui.phone) {
        if (w.snap === "left" || w.snap === "tl" || w.snap === "tr") { return [0, 0, 100, 50]; }
        if (w.snap) { return [0, 50, 100, 50]; }
        return [0, 0, 100, 100];
      }
      if (w.state === "max" || (w.state === "min" && v.wasMax)) { return [0, 0, 100, 100]; }
      if (w.snap) { return ZONE_RECT[w.snap]; }
      if (ww === 70 && h === 75 && a.w && a.h) {   // not moved yet: the app's own opening size
        if (def.w) { ww = def.w > 100 ? def.w / a.w * 100 : def.w; }
        if (def.h) { h = def.h > 100 ? def.h / a.h * 100 : def.h; }
        ww = Math.min(ww, 96); h = Math.min(h, 96);
        x = Math.max(0, Math.min(x, 100 - ww)); y = Math.max(0, Math.min(y, 100 - h));
      }
      return [x, y, ww, h];
    }
    function renderWindows() {
      var s = pc.s, seen = {}, front = frontWin();
      s.wins.forEach(function (w, z) {
        var v = views[w.id];
        seen[w.id] = true;
        if (v && v.app !== w.app) { dropView(w.id); v = null; }
        var shown = w.desk === s.desk && w.state !== "min";
        if (!v) { if (!shown) { return; } v = views[w.id] = makeView(w); }
        v.node.hidden = !shown;
        if (w.state === "max") { v.wasMax = true; } else if (w.state !== "min") { v.wasMax = false; }
        v.node.style.zIndex = z + 1;
        v.node.classList.toggle("is-front", !!front && front.id === w.id);
        v.node.classList.toggle("is-max", w.state === "max" || (ui.phone && !w.snap));
        v.node.classList.toggle("is-snapped", !!w.snap);
        v.node.classList.toggle("is-stuck", stuck(w.app));
        var t = titleOf(w);
        if (v.title !== t) { v.title = t; v.text.textContent = t; v.node.setAttribute("aria-label", t); }
        var big = w.state === "max" || !!w.snap;
        if (v.big !== big) {
          v.big = big;
          v.max.firstChild.innerHTML = svg(big ? "restore" : "maximise");
          v.max.setAttribute("aria-label", big ? "Restore" : "Maximize");
          v.max.title = big ? "Restore" : "Maximize";
        }
        if (shown && !v.node.classList.contains("is-dragging")) {
          var g = moving && moving.id === w.id ? [moving.x, moving.y, moving.w, moving.h] : geometry(w, v);
          if (v.pos !== g.join()) { v.pos = g.join(); setRect(v.node, g[0], g[1], g[2], g[3]); }
        }
        var def = APPS[w.app];
        if (!v.made) {
          v.made = true; v.def = def;
          if (def) { def.make(w, v.body, ui); }
          else { v.body.appendChild(el("p", "win-empty", "This app is not on the practice PC.")); }
        }
        if (def && def.update) { def.update(w, v.body, ui); }
      });
      Object.keys(views).forEach(function (id) { if (!seen[id]) { dropView(id); } });
    }
    function dropView(id) {
      var v = views[id];
      if (v.def && v.def.close) { v.def.close({ id: Number(id), app: v.app }, v.body, ui); }
      winsBox.removeChild(v.node);
      delete views[id];
    }
    winsBox.addEventListener("keydown", function (e) {
      if (!moving) { return; }
      var step = 2, k = e.key, size = moving.mode === "size";
      if (k === "Enter") { endMove(true); }
      else if (k === "Escape") { endMove(false); }
      else if (k.indexOf("Arrow") === 0) {
        var dx = k === "ArrowLeft" ? -step : k === "ArrowRight" ? step : 0, dy = k === "ArrowUp" ? -step : k === "ArrowDown" ? step : 0;
        if (size) { moving.w = Math.max(25, Math.min(100, moving.w + dx)); moving.h = Math.max(25, Math.min(100, moving.h + dy)); }
        else { moving.x = Math.max(-20, Math.min(90, moving.x + dx)); moving.y = Math.max(0, Math.min(90, moving.y + dy)); }
        setRect(moving.node, moving.x, moving.y, moving.w, moving.h);
      } else { return; }
      e.preventDefault(); e.stopPropagation();
    }, true);

    /* ---- taskbar ---- */
    var barSig = "";
    function appWins(app) { return onThisDesk().filter(function (w) { return w.app === app; }); }
    function barClick(app) {
      var list = appWins(app), f = frontWin(), node = barApps.querySelector("[data-app='" + app + "']");
      closeFly();
      if (!list.length) { act("open", { app: app }); return; }
      if (list.length > 1) {
        menu(list.map(function (w) { return { label: titleOf(w), icon: appIcon(app, pc.s), fn: function () { act("front", { id: w.id, app: app }); focusWin(winById(w.id)); } }; }), node);
        return;
      }
      var w = list[0];
      if (f && f.id === w.id) { act("min", { id: w.id, app: app }); }
      else { act("front", { id: w.id, app: app }); focusWin(winById(w.id)); }
    }
    function pinItems(app, fromStart) {
      var s = pc.s, onStart = s.start.indexOf(app) >= 0, onBar = s.taskbar.indexOf(app) >= 0, items = [];
      if (fromStart) {
        items.push({ label: onStart ? "Unpin from Start" : "Pin to Start", icon: onStart ? "unpin" : "pin", fn: function () {
          act(onStart ? "unpin" : "pin", onStart ? { app: app, from: "start" } : { app: app, to: "start" });
        } });
      }
      items.push({ label: onBar ? "Unpin from taskbar" : "Pin to taskbar", icon: onBar ? "unpin" : "pin", fn: function () {
        act(onBar ? "unpin" : "pin", onBar ? { app: app, from: "taskbar" } : { app: app, to: "taskbar" });
      } });
      return items;
    }
    function barMenu(app, node) {
      var list = appWins(app);
      var items = pinItems(app, false);
      if (list.length) {
        items.push({ label: list.length > 1 ? "Close all windows" : "Close window", icon: "close", fn: function () {
          list.forEach(function (w) { closeWin({ id: w.id, app: app }); });
        } });
      }
      menu(items, node);
    }
    function renderBar() {
      var s = pc.s, set = s.set;
      var ids = s.taskbar.filter(function (a) { return s.apps[a] && s.apps[a].on; });
      onThisDesk().forEach(function (w) { if (ids.indexOf(w.app) < 0) { ids.push(w.app); } });
      var sig = ids.join();
      if (sig !== barSig) {
        barSig = sig;
        rebuild(barApps, function () {
          barApps.appendChild(searchBtn); barApps.appendChild(viewBtn);
          ids.forEach(function (app) {
            var b = iconButton("win-tb win-tb-app", appIcon(app, s), appName(app), function () { barClick(app); });
            b.setAttribute("data-app", app); b.setAttribute("data-key", app);
            onMenu(b, function () { barMenu(app, b); });
            barApps.appendChild(b);
          });
        });
      }
      var f = frontWin();
      Array.prototype.forEach.call(barApps.querySelectorAll("[data-app]"), function (b) {
        var app = b.getAttribute("data-app"), n = appWins(app).length, on = !!f && f.app === app;
        b.classList.toggle("is-running", n > 0);
        b.classList.toggle("is-front", on);
        b.setAttribute("aria-label", appName(app) + (n ? (on ? ", open, in front" : ", open") : ""));
        if (app === "bin") { b.firstChild.innerHTML = svg(appIcon(app, s)); }
      });
      var lit = barApps.querySelector(".is-front");   // narrow screens: the button of the window in front stays in view
      if (lit && barApps.scrollWidth > barApps.clientWidth) { barApps.scrollLeft = lit.offsetLeft - barApps.offsetLeft - barApps.clientWidth + lit.offsetWidth + 8; }
      usbBtn.hidden = !s.dev.usb;
      var net = s.set.airplane ? "airplane" : s.net.online ? "wifi" : "wifi-off", vol = set.mute || !set.volume ? "volume-mute" : "volume";
      var qsig = net + vol;
      if (quickBtn.getAttribute("data-sig") !== qsig) {
        quickBtn.setAttribute("data-sig", qsig);
        empty(quickBtn);
        [net, vol, "battery"].forEach(function (n) { quickBtn.appendChild(icon(n)); });
        var label = "Quick settings: " + (s.set.airplane ? "airplane mode" : s.net.online ? "internet connected" : "no internet") + ", " + (vol === "volume" ? "sound on" : "muted") + ", battery";
        quickBtn.setAttribute("aria-label", label);
        quickBtn.title = "Quick settings";
      }
      var count = s.notes.length, mute = set.dnd ? "bell-off" : "bell";
      if (bell.getAttribute("data-sig") !== mute) { bell.setAttribute("data-sig", mute); empty(bell); bell.appendChild(icon(mute)); }
      badge.textContent = count || "";
      badge.hidden = !count;
      clockBtn.setAttribute("aria-label", NOW_TIME + ", " + LONG_DATE + ". " + count + " notifications" + (set.dnd ? ", do not disturb is on" : ""));
      clockBtn.title = "Notifications and calendar";
    }
    barMain.addEventListener("keydown", function (e) {
      if (["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"].indexOf(e.key) < 0) { return; }
      var all = Array.prototype.slice.call(bar.querySelectorAll("button:not([hidden])")), i = all.indexOf(e.target);
      if (i < 0) { return; }
      e.preventDefault();
      focus(all[(i + (e.key === "ArrowLeft" || e.key === "ArrowUp" ? all.length - 1 : 1)) % all.length]);
    });
    [startBtn, searchBtn, viewBtn, quickBtn, clockBtn].forEach(function (b) { b.setAttribute("aria-expanded", "false"); });

    /* ---- Start ---- */
    function installed(app) { return app !== "bin" && !!pc.s.apps[app] && pc.s.apps[app].on; }
    function appMenu(app, at) {
      var items = pinItems(app, true);
      if (!Run.APPS[app].fixed) {
        items.push({ sep: true });
        items.push({ label: "Uninstall", icon: "delete", fn: function () {
          dialog({ title: "Uninstall " + appName(app) + "?", text: "The app and its information will be removed from this PC.",
            buttons: [{ label: "Uninstall", main: true, fn: function () { if (act("uninstall", { app: app }).ok) { toast("Uninstalled", appName(app) + " was removed."); } } }, { label: "Cancel" }] });
        } });
      }
      menu(items, at);
    }
    function launch(app) { closeFly(); if (act("open", { app: app }).ok) { focusWin(frontWin()); } }
    function appButton(app, group, cls) {
      var b = labelled(cls || "win-app", appIcon(app, pc.s), appName(app), function () { launch(app); });
      b.setAttribute("data-app", app);
      keyed(b, group + ":" + app);
      onMenu(b, function (at) { appMenu(app, at); });
      return b;
    }
    function openStart(search) {
      var f = openFly("start", "win-start", "Start", startBtn);
      var head = el("div", "win-start-search");
      var input = el("input", "win-input");
      input.type = "search"; input.placeholder = "Search for apps, settings and files"; input.autocomplete = "off";
      input.setAttribute("aria-label", "Search");
      head.appendChild(icon("search")); head.appendChild(input);
      var body = el("div", "win-start-body"), foot = el("div", "win-start-foot");
      f.node.appendChild(head); f.node.appendChild(body); f.node.appendChild(foot);
      var who = labelled("win-who", "person", pc.s.user, function () {
        menu([{ label: "Change account settings", icon: "settings", fn: function () { closeFly(); act("open", { app: "settings", page: "accounts" }); } },
          { label: "Lock", icon: "lock", fn: function () { act("lock"); } }, { label: "Sign out", icon: "person", fn: function () { act("lock"); } }], who);
      });
      var pw = iconButton("win-power-btn2", "power", "Power", function () { powerMenu(pw); });
      foot.appendChild(who); foot.appendChild(pw);
      var sig = "", timer = null, sent = "";
      function sendSearch() {
        G.clearTimeout(timer);
        var t = input.value.trim();
        if (t && t !== sent) { sent = t; act("search", { text: t, where: "start" }); }
      }
      function results(q) {
        var s = pc.s, low = q.toLowerCase(), out = [];
        Object.keys(Run.APPS).forEach(function (a) { if (installed(a) && appName(a).toLowerCase().indexOf(low) >= 0) { out.push({ kind: "Apps", app: a, name: appName(a), icon: appIcon(a, s) }); } });
        PAGES.forEach(function (p) {
          if ((p[0] + " " + p[2]).toLowerCase().split(/\s+/).some(function (word) { return word.indexOf(low) === 0; }) || p[0].toLowerCase().indexOf(low) >= 0) {
            out.push({ kind: "Settings", page: p[1], name: p[0], icon: "settings" });
          }
        });
        Object.keys(s.fs).forEach(function (k) { if (k.indexOf("/") > 0 && base(k).toLowerCase().indexOf(low) >= 0) { out.push({ kind: "Files", path: k, name: fileName(k), icon: fileIcon(k) }); } });
        return out;
      }
      function pick(r) {
        sendSearch(); closeFly();
        var ok = r.app ? act("open", { app: r.app }) : r.page ? act("open", { app: "settings", page: r.page }) : openFile(r.path);
        if (ok && ok.ok) { focusWin(frontWin()); }
      }
      function section(title, extra) {
        var sec = el("section", "win-sec"), h = el("div", "win-sec-head");
        h.appendChild(el("h2", "", title));
        if (extra) { h.appendChild(extra); }
        sec.appendChild(h);
        body.appendChild(sec);
        return sec;
      }
      function fill() {
        var s = pc.s, q = input.value.trim();
        if (q) {
          var found = results(q), kind = "", sec = null, counts = {};
          if (!found.length) { body.appendChild(el("p", "win-empty", "Nothing found for \"" + q + "\".")); }
          found.forEach(function (r, i) {
            if (r.kind !== kind) { kind = r.kind; sec = section(kind); }
            counts[kind] = (counts[kind] || 0) + 1;
            if (counts[kind] > 6) { return; }
            var b = labelled("win-row" + (i === 0 ? " is-best" : ""), r.icon, r.name, function () { pick(r); });
            if (r.path) { b.appendChild(el("span", "win-row-sub", r.path.slice(0, -base(r.path).length - 1))); }
            if (r.app) { onMenu(b, function (at) { appMenu(r.app, at); }); b.setAttribute("data-app", r.app); }
            sec.appendChild(keyed(b, "r:" + (r.app || r.path || r.name)));
          });
          return;
        }
        if (s.set.start_pinned) {
          var pinned = section("Pinned"), grid = el("div", "win-grid");
          s.start.filter(installed).forEach(function (a) { grid.appendChild(appButton(a, "pin")); });
          pinned.appendChild(grid);
        }
        if (s.set.start_recent) {
          var files = Object.keys(s.fs).filter(function (k) { return !s.fs[k].d; })
            .sort(function (a, b) { return String(s.fs[b].date).localeCompare(String(s.fs[a].date)); }).slice(0, 4);
          var recent = section("Recent"), rg = el("div", "win-recent");
          files.forEach(function (p) {
            var b = labelled("win-row", fileIcon(p), fileName(p), function () { closeFly(); if (openFile(p).ok) { focusWin(frontWin()); } });
            var d = s.fs[p].date.slice(0, 10).split("-");
            b.appendChild(el("span", "win-row-sub", d[2] + "/" + d[1] + "/" + d[0]));
            rg.appendChild(keyed(b, "f:" + p));
          });
          recent.appendChild(rg);
        }
        if (s.set.start_all) {
          var views3 = el("div", "win-views");
          views3.setAttribute("role", "group"); views3.setAttribute("aria-label", "View of All");
          [["category", "Category"], ["grid", "Grid"], ["list", "List"]].forEach(function (v) {
            var b = button("win-chip", v[1], function () { startView = v[0]; sig = ""; f.update(); });
            b.setAttribute("aria-pressed", String(startView === v[0]));
            views3.appendChild(keyed(b, "v:" + v[0]));
          });
          var all = section("All", views3), apps = Object.keys(Run.APPS).filter(installed).sort(function (a, b) { return appName(a).localeCompare(appName(b)); });
          if (startView === "category") {
            var cats = el("div", "win-cats");
            CATEGORIES.forEach(function (c) {
              var have = c[1].concat(Object.keys(Run.APPS).filter(function (a) { return Run.APPS[a].group === c[0]; })).filter(installed);
              if (!have.length) { return; }
              var box = el("div", "win-cat"), g = el("div", "win-grid");
              box.appendChild(el("h3", "", c[0]));
              have.forEach(function (a) { g.appendChild(appButton(a, "all")); });
              box.appendChild(g); cats.appendChild(box);
            });
            all.appendChild(cats);
          } else {
            var wrap = el("div", startView === "grid" ? "win-grid" : "win-list");
            apps.forEach(function (a) { wrap.appendChild(appButton(a, "all", startView === "grid" ? "win-app" : "win-row")); });
            all.appendChild(wrap);
          }
        }
      }
      f.update = function () {
        var s = pc.s;
        f.node.setAttribute("data-size", s.set.start_size);
        var now = JSON.stringify([input.value.trim(), startView, s.start, s.set.start_pinned, s.set.start_recent, s.set.start_all, s.set.file_ext,
          Object.keys(s.apps).filter(installed), Object.keys(s.fs)]);
        if (now === sig) { return; }
        sig = now;
        rebuild(body, fill);
      };
      input.addEventListener("input", function () {
        G.clearTimeout(timer);
        timer = G.setTimeout(function () { if (fly === f) { sendSearch(); } }, 800);
        body.scrollTop = 0;
        f.update();
      });
      input.addEventListener("keydown", function (e) {
        if (e.key === "Enter") { e.preventDefault(); var r = results(input.value.trim()); if (input.value.trim() && r.length) { pick(r[0]); } }
      });
      f.node.addEventListener("keydown", function (e) {
        if (e.key !== "ArrowDown" && e.key !== "ArrowUp") { return; }
        var all = [input].concat(Array.prototype.slice.call(body.querySelectorAll("button"))), i = all.indexOf(e.target);
        if (i < 0) { return; }
        e.preventDefault();
        focus(all[Math.max(0, Math.min(all.length - 1, i + (e.key === "ArrowDown" ? 1 : -1)))]);
      });
      f.update();
      focus(search || !TOUCH ? input : body.querySelector(".win-app, .win-row") || f.node);
    }

    /* ---- Task View and desktops ---- */
    function renameDesk(n) {
      dialog({ title: "Rename desktop", input: pc.s.desks[n], buttons: [{ label: "Rename", main: true, fn: function (v) { return act("desk_name", { n: n, name: v }).ok; } }, { label: "Cancel" }] });
    }
    function winCard(w, pick) {
      var b = button("win-card-main", "", pick);
      var h = el("span", "win-card-head"); h.appendChild(icon(appIcon(w.app, pc.s))); h.appendChild(el("span", "", titleOf(w)));
      var pic = el("span", "win-card-pic"); pic.appendChild(icon(appIcon(w.app, pc.s)));
      b.appendChild(h); b.appendChild(pic);
      return b;
    }
    function openTaskView() {
      var f = openFly("taskview", "win-taskview", "Task View", viewBtn), sig = "";
      var cards = el("div", "win-cards"), strip = el("div", "win-desks");
      f.node.appendChild(cards); f.node.appendChild(strip);
      cards.addEventListener("click", function (e) { if (e.target === cards) { closeFly(); } });
      f.update = function () {
        var s = pc.s, list = onThisDesk();
        var now = JSON.stringify([s.desk, s.desks, list.map(function (w) { return [w.id, titleOf(w)]; })]);
        if (now === sig) { return; }
        sig = now;
        rebuild(cards, function () {
          if (!list.length) { cards.appendChild(el("p", "win-empty", "No open windows on this desktop.")); }
          list.slice().reverse().forEach(function (w) {
            var card = el("div", "win-card");
            var main2 = winCard(w, function () { closeFly(); act("front", { id: w.id, app: w.app }); focusWin(winById(w.id)); });
            keyed(main2, "w:" + w.id);
            var more = iconButton("win-card-btn", "more", "Move " + titleOf(w) + " to another desktop", function () {
              menu([{ label: "Move to", icon: "taskview", items: moveToDesk(w.id).concat([{ label: "New desktop", icon: "plus", off: s.desks.length >= 8, fn: function () {
                if (act("desk_new").ok) { act("desk_move", { id: w.id, app: w.app, n: pc.s.desks.length - 1 }); }
              } }]) }, { label: "Close", icon: "close", fn: function () { closeWin({ id: w.id, app: w.app }); } }], more);
            });
            keyed(more, "m:" + w.id);
            var x = iconButton("win-card-btn win-card-x", "close", "Close " + titleOf(w), function () { closeWin({ id: w.id, app: w.app }); });
            keyed(x, "x:" + w.id);
            onMenu(main2, function () { more.click(); });
            card.appendChild(main2); card.appendChild(more); card.appendChild(x);
            cards.appendChild(card);
          });
        });
        rebuild(strip, function () {
          s.desks.forEach(function (name, i) {
            var box = el("div", "win-deskbox" + (i === s.desk ? " is-on" : ""));
            var go = labelled("win-deskgo", "desktop", name, function () { closeFly(); act("desk_go", { n: i }); focusWin(frontWin()); if (!frontWin()) { focus(viewBtn); } });
            if (i === s.desk) { go.setAttribute("aria-current", "true"); }
            keyed(go, "d:" + i);
            var ren = iconButton("win-card-btn", "rename", "Rename " + name, function () { renameDesk(i); });
            keyed(ren, "dr:" + i);
            box.appendChild(go); box.appendChild(ren);
            if (s.desks.length > 1) {
              var del = iconButton("win-card-btn win-card-x", "close", "Close " + name, function () { act("desk_close", { n: i }); });
              keyed(del, "dx:" + i);
              box.appendChild(del);
            }
            onMenu(go, function () {
              menu([{ label: "Rename", icon: "rename", fn: function () { renameDesk(i); } },
                { label: "Close", icon: "close", off: s.desks.length < 2, fn: function () { act("desk_close", { n: i }); } }], go);
            });
            strip.appendChild(box);
          });
          strip.appendChild(keyed(labelled("win-desknew", "desk-new", "New desktop", function () { act("desk_new"); }), "new"));
        });
      };
      f.update();
      focus(cards.querySelector("button") || strip.querySelector("button"));
    }

    /* ---- Alt+Tab ---- */
    function switcher() {
      var list = onThisDesk().slice().reverse();
      if (flyIs("switch")) { fly.step(); return; }
      if (!list.length) { toast("Alt+Tab", "Open a window first."); return; }
      var opener = DOC.activeElement && desk.contains(DOC.activeElement) ? DOC.activeElement : null;
      var f = openFly("switch", "win-switch", "Switch windows", null), nodes = [], at = 0;
      f.opener = opener;
      var box = el("div", "win-switch-box");
      f.node.appendChild(box);
      function choose(i) { var w = list[i]; closeFly(); act("switch", { id: w.id, app: w.app }); focusWin(winById(w.id)); }
      list.forEach(function (w, i) { var c = el("div", "win-card"); var b = winCard(w, function () { choose(i); }); c.appendChild(b); box.appendChild(c); nodes.push(b); });
      box.appendChild(el("p", "win-switch-help", "Choose a window. Alt+Tab or Tab moves along, Enter switches."));
      f.step = function (back) { at = (at + (back ? list.length - 1 : 1)) % list.length; focus(nodes[at]); };
      f.node.addEventListener("keydown", function (e) {
        if (e.key === "Tab" || e.key === "ArrowRight" || e.key === "ArrowLeft") { e.preventDefault(); e.stopPropagation(); f.step(e.shiftKey || e.key === "ArrowLeft"); }
      });
      if (list.length > 1 && list[0].state !== "min") { at = 1; }
      focus(nodes[at]);
    }

    /* ---- Clipboard history (Win+V) ---- */
    function openClipboard() {
      var f = openFly("clip", "win-clip", "Clipboard", null), sig = "";
      var body = el("div", "win-clip-body");
      f.node.appendChild(el("h2", "win-fly-head", "Clipboard"));
      f.node.appendChild(body);
      f.update = function () {
        var s = pc.s, now = JSON.stringify([s.set.clip_history, s.clip.items]);
        if (now === sig) { return; }
        sig = now;
        rebuild(body, function () {
          if (!s.set.clip_history) {
            body.appendChild(el("p", "", "Clipboard history keeps the things you copy, so you can paste an older one. It is off."));
            body.appendChild(keyed(button("win-btn win-btn--main", "Turn on", function () { act("set", { key: "clip_history", value: true }); }), "on"));
            return;
          }
          if (!s.clip.items.length) { body.appendChild(el("p", "win-empty", "Nothing here yet. Copy some text first.")); return; }
          body.appendChild(keyed(button("win-btn", "Clear all", function () { act("clip_clear"); }), "clear"));
          s.clip.items.forEach(function (it) {
            var row = el("div", "win-clip-item");
            var use = button("win-clip-use", it.text, function () { closeFly(); act("clip_use", { id: it.id }); focusWin(frontWin()); });
            var pin = iconButton("win-card-btn", it.pin ? "unpin" : "pin", it.pin ? "Unpin" : "Pin", function () { act("clip_pin", { id: it.id }); });
            pin.setAttribute("aria-pressed", String(!!it.pin));
            row.classList.toggle("is-pinned", !!it.pin);
            row.appendChild(keyed(use, "u:" + it.id)); row.appendChild(keyed(pin, "p:" + it.id));
            body.appendChild(row);
          });
        });
      };
      f.update();
      focus(body.querySelector("button") || f.node);
    }

    /* ---- Voice typing (Win+H): no microphone is ever used ---- */
    function openVoice() {
      var f = openFly("voice", "win-voice", "Voice typing", null);
      var head = el("div", "win-voice-head");
      head.appendChild(icon("microphone")); head.appendChild(el("h2", "win-fly-head", "Voice typing"));
      head.appendChild(iconButton("win-card-btn", "close", "Close voice typing", function () { closeFly(); focusWin(frontWin()); }));
      f.node.appendChild(head);
      f.node.appendChild(el("p", "win-voice-note", "Practice only: your microphone is not used. Pick or type what you would say."));
      function say(text) { if (text.trim()) { act("voice_type", { text: text }); } }
      var list = el("div", "win-voice-list");
      (own(pc.s, "sayings") || SAYINGS).forEach(function (t) { list.appendChild(button("win-chip", t, function () { say(t + " "); })); });
      f.node.appendChild(list);
      var row = el("form", "win-voice-row"), input = el("input", "win-input");
      input.type = "text"; input.placeholder = "Type what you say"; input.setAttribute("aria-label", "Words to say");
      var go = button("win-btn win-btn--main", "Say it"); go.type = "submit";
      row.appendChild(input); row.appendChild(go);
      row.addEventListener("submit", function (e) { e.preventDefault(); say(input.value); input.value = ""; });
      f.node.appendChild(row);
      focus(list.querySelector("button"));
    }

    /* ---- shortcuts ---- */
    function userKey(combo) {
      var on = pc.s.power === "on", f = frontWin();
      var panels = { "win": "start", "win+v": "clip", "win+a": "quick", "win+n": "notices", "win+tab": "taskview", "win+z": "snap", "win+h": "voice", "win+p": "quick" };
      if (panels[combo] && flyIs(panels[combo])) { closeFly(); return; }
      if (combo === "alt+tab" && on) { closeMenu(); switcher(); return; }
      if (combo === "alt+f4" && on && !f) {
        dialog({ title: "Shut Down Windows", text: "What do you want the PC to do?",
          choices: [{ value: "shutdown", label: "Shut down" }, { value: "restart", label: "Restart" }, { value: "sleep", label: "Sleep" }],
          buttons: [{ label: "OK", main: true, fn: function (v) { act(v); } }, { label: "Cancel" }] });
        return;
      }
      if (!panels[combo]) { closeMenu(); closeFly(); }
      if (combo === "alt+f4" && on && f && APPS[f.app] && APPS[f.app].beforeClose && APPS[f.app].beforeClose(f, views[f.id].body, ui) === false) { return; }
      act("key", { combo: combo });
    }
    function panelKey(combo) {
      var f = frontWin();
      if (combo === "win" || combo === "win+s") { openStart(false); }
      else if (combo === "win+v") { openClipboard(); }
      else if (combo === "win+a") { showPanel("quick"); }
      else if (combo === "win+p") { showPanel("quick"); var tile = desk.querySelector('[data-key="q:project"]'); if (tile) { tile.click(); } }
      else if (combo === "win+n") { showPanel("notices"); }
      else if (combo === "win+tab") { openTaskView(); }
      else if (combo === "win+h") { openVoice(); }
      else if (combo === "win+z") { if (f) { snapLayouts(f.id, null, false); } else { toast("Snap layouts", "Open a window first."); } }
      else if (combo === "win+left" || combo === "win+right") { if (f && f.snap) { snapAssist(f.id); } }
      else if (combo === "prtscn") { toast("Copied", "A picture of the screen is on the clipboard."); }
    }

    desk.addEventListener("keydown", function (e) {
      if (e.defaultPrevented || pc.s.power !== "on") { return; }
      var k = e.key.toLowerCase(), ctrl = e.ctrlKey || e.metaKey, t = e.target;
      var typing = t.tagName === "INPUT" || t.tagName === "TEXTAREA" || t.tagName === "SELECT" || t.isContentEditable;
      var combo = null;
      if (k === "escape") {
        if (openDialog) { openDialog.close(); } else if (openMenu) { closeMenu(true); } else if (fly) { var o = fly.opener; closeFly(); focus(o || desk); } else if (ctrl && e.shiftKey) { combo = "ctrl+shift+esc"; } else { return; }
      }
      else if (openDialog) { return; }
      else if (e.altKey && k === "f4") { combo = "alt+f4"; }
      else if (ctrl && !e.altKey && k === "s") { combo = frontWin() && frontWin().app === "notepad" ? "ctrl+s" : ""; }
      else if (ctrl && !e.altKey && !typing && (k === "z" || k === "y" || k === "v")) { combo = "ctrl+" + k; }
      else { return; }
      e.preventDefault(); e.stopPropagation();
      if (combo) { userKey(combo); }
    });
    desk.addEventListener("pointerdown", function (e) {
      if (openMenu && !openMenu.node.contains(e.target)) {
        var from = openMenu.from;
        closeMenu();
        if (from && from.contains(e.target) && from !== desk) { e.stopPropagation(); return; }
      }
      if (fly && !fly.node.contains(e.target) && !(fly.opener && fly.opener.contains(e.target)) && !(openMenu && openMenu.node.contains(e.target)) && !(openDialog && layer.contains(e.target))) {
        if (!(fly.name === "voice" && e.target.closest(".win-window"))) { closeFly(); }
      }
      if (!e.target.closest(".win-bar, .win-peek")) { desk.classList.remove("is-peek"); }
    }, true);
    DOC.addEventListener("pointerdown", function (e) {
      if (!desk.contains(e.target) && !keys.contains(e.target)) { closeMenu(); if (fly && (fly.name === "snap" || fly.name === "start")) { closeFly(); } }
    }, true);

    /* ---- the on-screen keys ---- */
    var keys = el("div", "win-keys");
    var keysBtn = button("win-keys-toggle", "⌨ Keys", function () {
      var open = keyRow.hidden;
      keyRow.hidden = !open;
      keysBtn.setAttribute("aria-expanded", String(open));
    });
    keysBtn.setAttribute("aria-expanded", "false");
    var keyRow = el("div", "win-keyrow");
    keyRow.hidden = true;
    keyRow.setAttribute("role", "group");
    keyRow.setAttribute("aria-label", "Keyboard shortcuts you can tap");
    KEY_ROW.forEach(function (k) { keyRow.appendChild(button("win-key", k[0], function () { userKey(k[1]); })); });
    keys.appendChild(keysBtn); keys.appendChild(keyRow);
    keys.addEventListener("pointerdown", function (e) { if (flyIs("switch")) { e.preventDefault(); } });

    /* ---- render ---- */
    var shownWall = "", rendering = false, again = false, noteIds = null;
    function attrs() {
      var set = pc.s.set;
      Object.keys(Run.KEYS).forEach(function (k) {
        var t = Run.KEYS[k].type;
        if ((t === "bool" || t === "enum") && k.indexOf("notify_") !== 0) { desk.setAttribute("data-set-" + k, String(set[k])); }
      });
      desk.setAttribute("data-theme", set.theme);
      desk.setAttribute("data-accent", set.accent);
      desk.setAttribute("data-side", set.taskbar_side);
      desk.setAttribute("data-align", set.taskbar_align);
      desk.classList.toggle("is-small-bar", !!set.taskbar_small);
      desk.classList.toggle("is-autohide", !!set.taskbar_hide);
      peek.hidden = !set.taskbar_hide;
    }
    function render() {
      if (!pc) { return; }
      if (rendering) { again = true; return; }
      rendering = true;
      var had = desk.contains(DOC.activeElement);
      attrs();
      renderPower();
      if (pc.s.power === "on") {
        if (shownWall !== pc.s.set.background) { shownWall = pc.s.set.background; wall.innerHTML = (G.WinBackgrounds || {})[shownWall] || ""; }
        renderIcons();
        renderWindows();
        renderBar();
        if (fly && fly.update) { fly.update(); }
      }
      EFFECTS.forEach(function (fn) { fn(pc.s, desk, ui); });
      rendering = false;
      if (again) { again = false; render(); return; }
      if (had && !desk.contains(DOC.activeElement)) {
        var f = pc.s.power === "on" && frontWin();
        focus(f && views[f.id] ? views[f.id].node : desk);
      }
    }
    function sizes() {
      var w = desk.clientWidth;
      if (!w) { return; }
      desk.classList.toggle("is-narrow", w < 640);
      desk.classList.toggle("is-tiny", w < 440);
    }
    function resized() { sizes(); Object.keys(views).forEach(function (id) { views[id].pos = ""; }); closeMenu(); if (flyIs("assist") || flyIs("snap")) { closeFly(); } render(); }
    if (G.ResizeObserver) {
      var last = "";
      new G.ResizeObserver(function () {
        var now = desk.clientWidth + "x" + desk.clientHeight;
        if (now !== last) { last = now; G.requestAnimationFrame(resized); }
      }).observe(desk);
    } else { G.addEventListener("resize", resized); }

    function changed(name, args) {
      var s = pc.s, combo = name === "key" ? args.combo : null;
      if (quiet) { return; }
      var front = frontWin(), before = front && views[front.id];
      if (name === "restart" || name === "shutdown" || name === "point_use" || name === "reset_pc" || (name === "scan" && args.kind === "offline")) {
        closeFly(); showCover(name === "shutdown" ? "Shutting down" : "Restarting");
      }
      render();
      if (noteIds) {
        s.notes.forEach(function (n) {
          if (noteIds.indexOf(n.id) < 0 && s.set.notify && !s.set.dnd && s.set["notify_" + n.app] !== false) { toast(n.title, n.text); }
        });
      }
      noteIds = s.notes.map(function (n) { return n.id; });
      if (s.power === "on" && (name === "open" || name === "key" || name === "mail_link")) {
        var f = frontWin();
        if (f && (name !== "key" || f !== front || !before)) { focusWin(f); }
        if (f && (name === "open" || name === "mail_link")) { announce(titleOf(f) + " opened"); }
      }
      if (s.power === "on" && (name === "snap" || name === "min" || name === "max" || name === "close")) { announce("Window " + ({ snap: "snapped", min: "minimised", max: "maximised", close: "closed" })[name]); }
      if (combo) { panelKey(combo); }
      hooks.changed();
    }

    function setMachine(m) {
      closeMenu(); closeFly(); endMove(false);
      if (openDialog) { openDialog.close(); }
      Object.keys(views).forEach(dropView);
      pc = m; ui.pc = m;
      selected = []; iconSig = ""; barSig = ""; shownPower = null; shownWall = ""; lastTap = "";
      noteIds = m.s.notes.map(function (n) { return n.id; });
      cover.hidden = true;
      empty(toasts);
      m.on(function (name, args) { if (m === pc) { changed(name, args); } });
      sizes();
      render();
    }

    return {
      desk: desk, keys: keys, ui: ui, setMachine: setMachine, render: resized,
      machine: function () { return pc; },
      quietly: function (fn) { quiet = true; try { fn(); } finally { quiet = false; } noteIds = pc.s.notes.map(function (n) { return n.id; }); render(); }
    };
  }

  /* ---------- 4. The editor ---------- */

  // kit: helpers from js/py-course.js. opts: { code, task: { win, checks }, taskId, onPass, win }
  function makeEditor(mount, opts, kit) {
    var isTask = !!opts.task, task = opts.task || {}, start = (isTask ? task.win : opts.win) || {};
    var root = el("div", "ce pc-editor pc-editor--win" + (isTask ? " pc-editor--task" : " pc-editor--try"));
    var status = el("p", "pc-status");
    status.setAttribute("role", "status");
    var msg = el("p", "win-msg");
    msg.hidden = true;
    function say(text, bad) { status.textContent = text; status.classList.toggle("ce-bad", !!bad); }
    function message(text) { msg.textContent = text || ""; msg.hidden = !text; }

    var saveTimer = null;
    function keep() {
      G.clearTimeout(saveTimer);
      saveTimer = null;
      if (!isTask || !shell.machine()) { return; }
      kit.progress.code[opts.taskId] = shell.machine().save();
      kit.saveProgress();
    }
    function keepSoon() { if (isTask && !saveTimer) { saveTimer = G.setTimeout(keep, 300); } }

    var shell = makeShell({ message: message, changed: function () { keepSoon(); } });
    root.appendChild(shell.desk);
    root.appendChild(msg);
    root.appendChild(shell.keys);
    root.appendChild(el("p", "win-note", "This is a practice PC. It cannot change your own computer."));

    var toolbar = el("div", "pc-toolbar"), submitBtn, againBtn, undoBtn, fullBtn, before = null;
    againBtn = button("quiz-button pdf-secondary", "Start again");
    againBtn.title = "Put the practice PC back to how it started";
    fullBtn = button("quiz-button pdf-secondary hc-fullbtn", "⛶ Full screen");
    fullBtn.title = "Make the practice PC bigger";
    fullBtn.setAttribute("aria-pressed", "false");
    if (isTask) {
      submitBtn = button("quiz-button pc-submit", "✓ Submit");
      submitBtn.setAttribute("data-pc-action", "");
      undoBtn = button("quiz-button pdf-secondary", "Undo");
      undoBtn.title = "Get your work back";
      undoBtn.hidden = true;
      [submitBtn, againBtn, undoBtn, fullBtn].forEach(function (b) { toolbar.appendChild(b); });
    } else { toolbar.appendChild(againBtn); toolbar.appendChild(fullBtn); }
    root.appendChild(toolbar);
    root.appendChild(status);
    var result = null;
    if (isTask) { result = el("div", "pc-result"); result.hidden = true; result.tabIndex = -1; root.appendChild(result); }
    mount.appendChild(root);

    function fresh() { return Run.machine(start); }
    function restore(saved) {
      var m = fresh();
      if (saved) { m.load(saved); }
      message("");
      shell.setMachine(m);
    }
    function clearMarks() {
      mount.parentNode.querySelectorAll("[data-pc-check]").forEach(function (li) {
        li.classList.remove("is-pass", "is-fail");
        var old = li.querySelector(".pc-check-msg");
        if (old) { old.remove(); }
      });
    }

    var fullBox = mount.closest("[data-pc-task]") || root;
    function setFull(on) {
      fullBox.classList.toggle("hc-full", on);
      DOC.documentElement.classList.toggle("hc-full-open", on);
      fullBtn.textContent = on ? "✕ Exit full screen" : "⛶ Full screen";
      fullBtn.setAttribute("aria-pressed", String(on));
      shell.render();
      if (!on) { fullBtn.scrollIntoView({ block: "nearest" }); }
    }
    fullBtn.addEventListener("click", function () {
      var on = !fullBox.classList.contains("hc-full");
      setFull(on);
      if (on && fullBox.requestFullscreen) { fullBox.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
      if (!on && DOC.fullscreenElement) { DOC.exitFullscreen().catch(function () { /* already closed */ }); }
    });
    DOC.addEventListener("fullscreenchange", function () { if (!DOC.fullscreenElement && fullBox.classList.contains("hc-full")) { setFull(false); } });

    againBtn.addEventListener("click", function () {
      var was = shell.machine().save(), changed = was !== fresh().save();
      if (changed && isTask) { before = was; undoBtn.hidden = false; }
      restore("");
      keep(); clearMarks();
      if (result) { result.hidden = true; }
      say("The practice PC is back to how it started." + (changed && isTask ? " Click Undo to get your work back." : ""));
    });
    if (isTask) {
      undoBtn.addEventListener("click", function () {
        if (before === null) { return; }
        restore(before); before = null; undoBtn.hidden = true; keep();
        say("Your work is back.");
      });
      submitBtn.addEventListener("click", function () {
        var typing = kit.keyboardOpen();
        typing = kit.closeKeyboard() || typing;
        keep(); clearMarks();
        var items = mount.parentNode.querySelectorAll("[data-pc-check]");
        var marks = Run.mark(task, shell.machine()), passed = marks.every(function (k) { return k.ok; });
        marks.forEach(function (k, i) {
          if (!items[i]) { return; }
          items[i].classList.add(k.ok ? "is-pass" : "is-fail");
          if (!k.ok) { items[i].appendChild(el("span", "pc-check-msg", k.message)); }
        });
        result.hidden = false;
        result.className = "pc-result " + (passed ? "is-pass" : "is-fail");
        result.innerHTML = passed ? "<p><strong>Great work!</strong> Your work passed every check.</p>"
          : "<p><strong>Not yet.</strong> Read the red notes in the list above, change your work, then click Submit again.</p>";
        say(passed ? "Every check passed." : "Some checks did not pass yet.", !passed);
        if (passed && opts.onPass) { opts.onPass(); }
        var scroll = function () { if (passed) { kit.resultThenContinue(result); } else { kit.reveal(result, false); } };
        if (typing) { kit.waitForSettle(scroll); } else { scroll(); }
      });
      G.addEventListener("pagehide", keep);
    }

    /* Start: a new PC, or the saved work */
    var saved = "";
    if (isTask && opts.code) {
      try { if (JSON.parse(opts.code).fs) { saved = opts.code; } } catch (e) { saved = ""; }
    }
    restore(saved);
    if (saved && saved !== fresh().save()) { say("Your work from last time is back."); }

    /* The help ladder (js/py-course.js) puts the solution on the practice PC with these */
    var taskBox = isTask ? mount.closest("[data-pc-task]") : null;
    if (taskBox) {
      taskBox.wdPage = {
        get: function () { return shell.machine().save(); },
        set: function (v) { restore(v); keep(); },
        solve: function () {
          restore("");
          shell.quietly(function () { Run.solve(task, shell.machine()); });
          keep(); clearMarks(); result.hidden = true;
        }
      };
    }

    return { focus: function () { focus(shell.desk); }, ui: shell.ui };
  }

  /* ---------- 5. Clock (a small app of its own) ---------- */

  addApp("clock", {
    title: "Clock", icon: "clock", w: 360, h: 340,
    make: function (win, body, ui) {
      var box = el("div", "win-clockapp");
      box.appendChild(el("p", "win-clockapp-time", NOW_TIME));
      box.appendChild(el("p", "win-clockapp-date", LONG_DATE + " 2026"));
      box.appendChild(el("h2", "", "Focus timer"));
      body.state = el("p", "win-clockapp-state");
      box.appendChild(body.state);
      body.starts = el("div", "win-clockapp-row");
      [15, 30, 45, 60].forEach(function (m) { body.starts.appendChild(button("win-btn", m + " minutes", function () { ui.act("focus_start", { min: m }); })); });
      box.appendChild(body.starts);
      body.stop = button("win-btn win-btn--main", "Stop focus session", function () { ui.act("focus_stop"); });
      box.appendChild(body.stop);
      body.appendChild(box);
    },
    update: function (win, body, ui) {
      var f = ui.pc.s.focus, had = body.contains(DOC.activeElement);
      body.state.textContent = f ? "Focus session running: " + f.min + " minutes. Do not disturb is on." : "Choose how long to focus.";
      body.starts.hidden = !!f;
      body.stop.hidden = !f;
      if (had && DOC.activeElement === DOC.body) { focus(f ? body.stop : body.starts.firstChild); }
    }
  });

  G.WinCourse = { app: addApp, panel: addPanel, effect: addEffect, editor: makeEditor, apps: APPS, panels: PANELS, worlds: OWN, own: own };
}(typeof window !== "undefined" ? window : globalThis));
