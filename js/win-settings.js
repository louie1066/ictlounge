/* The Windows 11 course: the Settings app, the Quick settings and Notifications panels, and the effects that settings
   have on the practice desktop. Load after js/win-course.js. Every change of state goes through ui.act.

   Parts of this file:
   1. Small helpers and form controls (rows)
   2. The pages of Settings (one table: PAGES)
   3. The Settings app: side list, search, breadcrumbs, back
   4. Quick settings panel
   5. Notifications and calendar panel
   6. Effects: brightness, night light, text size and scale, contrast, colour filters, pointer, magnifier,
      captions, narrator, on-screen keyboard

   Page ids (win.data.page): a category ("system", "bluetooth", "network", "personalisation", "apps", "accounts",
   "time", "gaming", "accessibility", "privacy", "update", "home") or "category/name" such as "system/display".
   "list" is the category list on a narrow window.
   Captions: an app that plays sound may put data-caption="words being said" on any element inside the desktop. */
(function (G) {
  "use strict";
  var WC = G.WinCourse, Run = G.WinRun, DOC = G.document;
  if (!WC || !Run) { return; }

  /* The practice PC may not have an action for app permissions yet: the switches work only when it has. */
  var CAN_PERM = !!Run.machine().act("perm", { what: "camera", on: false }).ok;

  /* ---------- 1. Helpers and rows ---------- */

  function pcName(s) { return (s.specs && s.specs.device) || WC.own(s, "pcName") || "MOONLIGHT-PC"; }
  function empty(n) { while (n.firstChild) { n.removeChild(n.firstChild); } }
  function keyed(n, key) { n.setAttribute("data-key", key); return n; }
  function focus(n) { if (n && n.focus) { n.focus({ preventScroll: true }); } }
  function appsOn(s) { return Object.keys(Run.APPS).filter(function (a) { return s.apps[a] && s.apps[a].on; }); }

  /* Fill a box again and keep the focus (by data-key), the scroll place and anything typed in data-keep fields */
  function refill(box, fill, fallback) {
    var home = box.closest(".win-window"), a = DOC.activeElement, had = !!a && box.contains(a) && (!home || home.classList.contains("is-front")), key = had ? a.getAttribute("data-key") : null, top = box.scrollTop, typed = {};
    Array.prototype.forEach.call(box.querySelectorAll("[data-keep]"), function (n) { typed[n.getAttribute("data-key")] = n.type === "checkbox" ? n.checked : n.value; });
    empty(box);
    fill();
    Array.prototype.forEach.call(box.querySelectorAll("[data-keep]"), function (n) {
      var k = n.getAttribute("data-key");
      if (typed[k] === undefined) { return; }
      if (n.type === "checkbox") { n.checked = typed[k]; } else { n.value = typed[k]; }
    });
    box.scrollTop = top;
    if (had) {
      var hit = key === null ? null : Array.prototype.filter.call(box.querySelectorAll("[data-key]"), function (n) { return n.getAttribute("data-key") === key && !n.disabled; })[0];
      focus(hit || (fallback && fallback()) || box.querySelector("button, select, input"));
    }
  }

  function setKey(ui, key, value) { return ui.act("set", { key: key, value: value }); }

  function toggle(ui, label, on, fn, key, off) {
    var b = ui.button("ws-switch", "", function () { fn(!on); });
    b.setAttribute("role", "switch");
    b.setAttribute("aria-checked", String(!!on));
    b.setAttribute("aria-label", label);
    b.appendChild(ui.el("span", "ws-switch-word", on ? "On" : "Off"));
    b.appendChild(ui.el("span", "ws-knob"));
    if (off) { b.disabled = true; }
    return keyed(b, key);
  }
  /* A slider: one act when the drag ends ("change"); the number follows the finger ("input") */
  function range(ui, label, value, min, max, unit, fn, key) {
    var box = ui.el("span", "ws-range"), r = ui.el("input"), out = ui.el("output", "ws-out", value + unit);
    r.type = "range"; r.min = min; r.max = max; r.step = 1; r.value = value;
    r.setAttribute("aria-label", label);
    r.addEventListener("input", function () { out.textContent = r.value + unit; });
    r.addEventListener("change", function () { fn(Number(r.value)); });
    keyed(r, key);
    box.appendChild(r); box.appendChild(out);
    return box;
  }
  function select(ui, label, value, opts, fn, key) {
    var sel = ui.el("select", "ws-select");
    sel.setAttribute("aria-label", label);
    opts.forEach(function (o) {
      var op = ui.el("option", "", o[1]);
      op.value = String(o[0]);
      op.selected = String(o[0]) === String(value);
      sel.appendChild(op);
    });
    sel.addEventListener("change", function () {
      var hit = opts.filter(function (o) { return String(o[0]) === sel.value; })[0];
      sel.value = String(value);   // the act draws the new value; a refused one stays as before
      fn(hit[0]);
    });
    return keyed(sel, key);
  }

  /* Row kinds. x = {ui, s, go, body} */
  var R = {
    head: function (text) { return function (x) { return x.ui.el("h3", "ws-head", text); }; },
    note: function (text) { return function (x) { return x.ui.el("p", "ws-note", text); }; },
    row: function (label, desc, control) {
      return function (x) {
        var row = x.ui.el("div", "ws-row"), text = x.ui.el("div", "ws-row-text");
        text.appendChild(x.ui.el("span", "ws-row-label", label));
        if (desc) { text.appendChild(x.ui.el("span", "ws-row-desc", desc)); }
        row.appendChild(text);
        if (control) {
          var c = x.ui.el("div", "ws-row-ctl");
          [].concat(control(x)).forEach(function (n) { c.appendChild(n); });
          row.appendChild(c);
        }
        return row;
      };
    },
    sw: function (label, key, desc) {
      return R.row(label, desc, function (x) { return toggle(x.ui, label, x.s.set[key], function (v) { setKey(x.ui, key, v); }, "s:" + key); });
    },
    slider: function (label, key, unit, desc) {
      return R.row(label, desc, function (x) {
        var d = Run.KEYS[key];
        return range(x.ui, label, x.s.set[key], d.min, d.max, unit || "", function (v) { setKey(x.ui, key, v); }, "r:" + key);
      });
    },
    choice: function (label, key, opts, desc) {
      return R.row(label, desc, function (x) { return select(x.ui, label, x.s.set[key], opts, function (v) { setKey(x.ui, key, v); }, "c:" + key); });
    },
    button: function (label, text, fn, desc, off, main) {
      return R.row(label, desc, function (x) {
        var b = x.ui.button("win-btn" + (main ? " win-btn--main" : ""), text, function () { fn(x); });
        b.setAttribute("aria-label", text === label ? text : text + ": " + label);
        b.disabled = !!off;
        return keyed(b, "b:" + label + ":" + text);
      });
    },
    info: function (label, value) { return R.row(label, "", function (x) { return x.ui.el("span", "ws-value", value); }); },
    link: function (label, page, desc, icon) {
      return function (x) {
        var b = x.ui.button("ws-link", "", function () { x.go(page); });
        b.appendChild(x.ui.icon(icon || "settings"));
        var t = x.ui.el("span", "ws-row-text");
        t.appendChild(x.ui.el("span", "ws-row-label", label));
        if (desc) { t.appendChild(x.ui.el("span", "ws-row-desc", desc)); }
        b.appendChild(t);
        b.appendChild(x.ui.icon("chevron-right"));
        return keyed(b, "l:" + page);
      };
    }
  };

  function confirm(ui, title, text, label, fn) {
    ui.dialog({ title: title, text: text, buttons: [{ label: label, main: true, fn: fn }, { label: "Cancel" }] });
  }
  function onOff(v) { return v ? "On" : "Off"; }
  function cap(t) { return t.charAt(0).toUpperCase() + t.slice(1); }
  var MINUTES = [[1, "1 minute"], [3, "3 minutes"], [5, "5 minutes"], [10, "10 minutes"], [15, "15 minutes"], [30, "30 minutes"], [60, "1 hour"], [0, "Never"]];
  var PICS = [["moon", "Moon"], ["popcorn", "Popcorn"], ["stars", "Stars"], ["plain", "Plain colour"], ["photo", "Photo"]];
  function pics(s) { return WC.own(s, "pcName") ? PICS.filter(function (p) { return p[0] !== "popcorn"; }) : PICS; }   // popcorn belongs to the cinema
  var ACCENTS = ["blue", "teal", "purple", "orange", "green", "pink"];
  var MODES = [["pc", "PC screen only"], ["duplicate", "Duplicate"], ["extend", "Extend"], ["second", "Second screen only"]];
  var FILTERS = [["none", "Off"], ["grey", "Greyscale"], ["redgreen", "Red-green"]];
  var CONTRASTS = [["none", "None"], ["night", "Night sky"], ["desert", "Desert"]];
  var TEMP = [["downloads", "Downloads folder", "Files you downloaded. Check them first!"], ["recycle", "Recycle Bin", "Things you already deleted"],
    ["temp", "Temporary files", "Left over from apps and Windows"], ["thumbs", "Thumbnails", "Small preview pictures, made again when needed"]];
  var OPENERS = { txt: ["notepad", "browser"], jpg: ["photos", "browser", "paint"], png: ["photos", "browser", "paint"], mp3: ["player", "browser"], mp4: ["player", "browser"], pdf: ["browser"] };
  var TROUBLE = [["network", "Network and internet"], ["audio", "Audio"], ["printer", "Printer"], ["bluetooth", "Bluetooth"], ["windows_update", "Windows Update"]];
  var BACKUP = ["Desktop", "Documents", "Pictures", "Videos", "Music"];

  /* The list of Wi-Fi networks: used by Settings and by Quick settings. st keeps which password box is open. */
  function wifiList(x, st, redraw) {
    var ui = x.ui, s = x.s, box = ui.el("div", "ws-nets");
    if (s.set.airplane || !s.set.wifi) {
      box.appendChild(ui.el("p", "ws-note", s.set.airplane ? "Airplane mode is on, so Wi-Fi is off." : "Wi-Fi is off. Turn it on to see networks."));
      return box;
    }
    s.dev.found.wifi.forEach(function (n) {
      var on = s.net.wifi === n.name, item = ui.el("div", "ws-net");
      var head = ui.button("ws-net-head", "", function () {
        if (on) { return; }
        if (!n.secure) { ui.act("wifi_join", { name: n.name }); return; }
        st.open = st.open === n.name ? null : n.name; st.error = ""; redraw();
        var pw = ui.root.querySelector("[data-key='pw:" + n.name + "']");
        focus(pw);
      });
      head.appendChild(ui.icon(n.secure ? "wifi-lock" : "wifi"));
      var t = ui.el("span", "ws-row-text");
      t.appendChild(ui.el("span", "ws-row-label", n.name));
      t.appendChild(ui.el("span", "ws-row-desc", on ? "Connected" + (s.net.online ? "" : ", no internet") : n.secure ? "Secured" : "Open, not private"));
      head.appendChild(t);
      if (!n.secure) { head.setAttribute("aria-label", "Connect to " + n.name + ", open network"); }
      if (!on && n.secure) { head.setAttribute("aria-expanded", String(st.open === n.name)); }
      item.appendChild(keyed(head, "n:" + n.name));
      if (on) {
        var act = ui.el("div", "ws-net-more");
        act.appendChild(keyed(ui.button("win-btn", "Disconnect", function () { ui.act("wifi_leave"); }), "dis"));
        act.appendChild(keyed(ui.button("win-btn", "Forget", function () { ui.act("wifi_leave"); }), "forget"));
        item.appendChild(act);
      } else if (st.open === n.name) {
        var form = ui.el("form", "ws-net-more"), pw = ui.el("input", "win-input ws-pass"), go = ui.el("button", "win-btn win-btn--main", "Connect"), err = ui.el("p", "ws-error", st.error || "");
        pw.type = "text"; pw.autocomplete = "off"; pw.spellcheck = false; pw.setAttribute("autocapitalize", "off");
        pw.setAttribute("aria-label", "Network security key for " + n.name);
        pw.placeholder = "Network password";
        pw.setAttribute("data-keep", "");
        keyed(pw, "pw:" + n.name);
        go.type = "submit";
        form.appendChild(pw); form.appendChild(keyed(go, "join")); form.appendChild(err);
        form.addEventListener("submit", function (e) {
          e.preventDefault();
          st.open = null;
          var r = ui.act("wifi_join", { name: n.name, pass: pw.value });
          if (!r.ok) { st.open = n.name; st.error = r.message; redraw(); }
        });
        item.appendChild(form);
      }
      box.appendChild(item);
    });
    return box;
  }
  function netStatus(s) {
    if (s.set.airplane) { return "Airplane mode is on."; }
    if (s.net.online) { return "Connected to " + s.net.wifi + ". You have internet."; }
    if (s.net.wifi) { return "Connected to " + s.net.wifi + ", but there is no internet. The router may need a restart."; }
    return "Not connected.";
  }

  /* ---------- 2. The pages ---------- */

  var CATS = [
    ["home", "Home", "home"], ["system", "System", "screen"], ["bluetooth", "Bluetooth & devices", "bluetooth"], ["network", "Network & internet", "wifi"],
    ["personalisation", "Personalization", "palette"], ["apps", "Apps", "apps"], ["accounts", "Accounts", "person"], ["time", "Time & language", "language"],
    ["gaming", "Gaming", "gamepad"], ["accessibility", "Accessibility", "accessibility"], ["privacy", "Privacy & security", "lock"], ["update", "Windows Update", "update"]
  ];
  var PAGES = {}, ORDER = [];
  /* id, title, icon, description, search words, rows(x) */
  function page(id, title, icon, desc, words, rows) { PAGES[id] = { id: id, title: title, icon: icon, desc: desc, words: words, rows: rows }; ORDER.push(id); }
  function kidLinks(cat) {
    return ORDER.filter(function (id) { return id.indexOf(cat + "/") === 0 && id.split("/").length === 2 && !PAGES[id].hide; })
      .map(function (id) { var p = PAGES[id]; return R.link(p.title, id, p.desc, p.icon); });
  }
  CATS.forEach(function (c) { page(c[0], c[1], c[2], "", "", function () { return kidLinks(c[0]); }); });

  PAGES.home.rows = function (x) {
    return [R.note(pcName(x.s) + " · " + x.s.user), R.link("Bluetooth & devices", "bluetooth", onOff(x.s.set.bluetooth), "bluetooth"),
      R.link("Wi-Fi", "network/wifi", netStatus(x.s), x.s.net.online ? "wifi" : "wifi-off"),
      R.link("Personalization", "personalisation", "Background, colors, Start, taskbar", "palette"),
      R.link("Windows Update", "update", x.s.upd.paused ? "Updates are paused" : "Keep this PC up to date", "update")];
  };

  /* System */
  page("system/display", "Display", "screen", "Brightness, night light, scale", "brightness night light scale resolution monitor screen second projector multiple displays", function (x) {
    return [R.slider("Brightness", "brightness", "%"), R.sw("Night light", "night_light", "Warmer colours that are easier on your eyes at night"),
      R.choice("Scale", "scale", [[100, "100% (Recommended)"], [125, "125%"], [150, "150%"], [175, "175%"]], "The size of text, apps and other items"),
      R.choice("Display resolution", "resolution", [["1920x1080", "1920 × 1080 (Recommended)"], ["1600x900", "1600 × 900"], ["1366x768", "1366 × 768"], ["1280x720", "1280 × 720"]]),
      R.head("Multiple displays"), R.choice("Multiple displays", "display_mode", MODES, x.s.dev.screen2 ? "A second screen is plugged in" : "No second screen is plugged in")];
  });
  page("system/sound", "Sound", "volume", "Volume, output, mono", "volume mute speakers audio output headphones mono", function (x) {
    var bt = x.s.dev.bt.filter(function (b) { return /headphone|speaker/i.test(b.name) && b.on; })[0];
    return [R.info("Output", bt ? bt.name : "Speakers"), R.slider("Volume", "volume"), R.sw("Mute", "mute"), R.sw("Mono audio", "mono", "Plays the same sound in both ears")];
  });
  page("system/notifications", "Notifications", "bell", "Alerts from apps, do not disturb", "do not disturb alerts banners quiet", function (x) {
    var rows = [R.sw("Notifications", "notify", "Get notifications from apps"), R.sw("Do not disturb", "dnd", "No banners. Notifications still collect in the list"), R.head("Notifications from apps and other senders")];
    ["mail", "store", "security", "backup", "browser", "clock", "settings"].filter(function (a) { return x.s.apps[a].on; }).forEach(function (a) { rows.push(R.sw(x.ui.appName(a), "notify_" + a)); });
    return rows;
  });
  page("system/focus", "Focus", "focus", "Start a focus session", "focus session timer minutes concentrate", function (x) {
    var f = x.s.focus, mins = x.body.focusMin || 30;
    if (f) { return [R.button("Focus session running: " + f.min + " minutes", "Stop focus session", function () { x.ui.act("focus_stop"); }, "Do not disturb is on")]; }
    return [R.row("Session length", "", function () {
      return select(x.ui, "Minutes", mins, [15, 25, 30, 45, 60, 90, 120].map(function (m) { return [m, m + " minutes"]; }), function (v) { x.body.focusMin = v; x.redraw(); }, "focusmin");
    }), R.button("Focus", "Start focus session", function () { x.ui.act("focus_start", { min: x.body.focusMin || 30 }); }, "Turns on do not disturb until you stop", false, true)];
  });
  page("system/power", "Power & battery", "battery", "Screen, sleep, energy saver", "power battery sleep screen off energy saver", function () {
    return [R.info("Battery level", "82%"), R.head("Screen, sleep, & hibernate timeouts"), R.choice("Turn my screen off after", "screen_off", MINUTES), R.choice("Make my device sleep after", "sleep_after", MINUTES),
      R.head("Battery"), R.sw("Energy saver", "energy_saver", "Saves battery by doing less in the background")];
  });
  page("system/storage", "Storage", "storage", "Space, Storage Sense, cleanup", "storage space disk cleanup sense temporary files delete full", function (x) {
    var st = x.s.store, used = st.total - st.free, pct = Math.round(used / st.total * 100);
    return [function (y) {
      var box = y.ui.el("div", "ws-card");
      box.appendChild(y.ui.el("p", "ws-row-label", used + " GB used, " + st.free + " GB free of " + st.total + " GB"));
      var bar = y.ui.el("div", "ws-bar");
      bar.setAttribute("role", "img"); bar.setAttribute("aria-label", pct + "% of the drive is used");
      var fill = y.ui.el("span"); fill.style.width = pct + "%"; bar.appendChild(fill); box.appendChild(bar);
      return box;
    }, R.sw("Storage Sense", "storage_sense", "Cleans up temporary files by itself"),
    R.head("Cleanup recommendations"), R.link("Temporary files", "system/storage/temp", "Choose what to remove", "delete")];
  });
  page("system/storage/temp", "Temporary files", "delete", "", "temporary files cleanup remove", function (x) {
    var picks = x.body.picks || (x.body.picks = { temp: true, thumbs: true });
    var rows = [R.note("Tick what you want to remove. You cannot get these back.")];
    TEMP.forEach(function (t) {
      rows.push(function (y) {
        var lab = y.ui.el("label", "ws-tick"), box = y.ui.el("input"), text = y.ui.el("span", "ws-row-text");
        box.type = "checkbox"; box.checked = !!picks[t[0]];
        box.addEventListener("change", function () { picks[t[0]] = box.checked; });
        keyed(box, "t:" + t[0]);
        text.appendChild(y.ui.el("span", "ws-row-label", t[1] + " (" + x.s.store.temp[t[0]] + " GB)"));
        text.appendChild(y.ui.el("span", "ws-row-desc", t[2]));
        lab.appendChild(box); lab.appendChild(text);
        return lab;
      });
    });
    rows.push(R.button("Remove the ticked files", "Remove files", function () {
      var items = TEMP.map(function (t) { return t[0]; }).filter(function (k) { return picks[k]; });
      if (!items.length) { x.ui.act("cleanup", { items: [] }); return; }
      confirm(x.ui, "Remove files", "Remove the ticked files for good?" + (picks.downloads ? " This includes everything in your Downloads folder." : ""), "Continue", function () {
        if (x.ui.act("cleanup", { items: items }).ok) { x.ui.toast("Storage", "The files were removed."); }
      });
    }, "", false, true));
    return rows;
  });
  page("system/multitasking", "Multitasking", "snap", "Snap windows", "snap windows multitasking layouts", function () { return [R.sw("Snap windows", "snap", "Drag a window to an edge to fit it into part of the screen")]; });
  page("system/clipboard", "Clipboard", "paste", "Clipboard history", "clipboard history copy paste clear", function (x) {
    return [R.sw("Clipboard history", "clip_history", "Press Win+V to see things you copied"),
      R.button("Clear clipboard data", "Clear", function () { if (x.ui.act("clip_clear").ok) { x.ui.toast("Clipboard", "Cleared. Pinned items stay."); } }, "Pinned items are kept")];
  });
  page("system/recovery", "Recovery", "history", "Reset this PC, restore", "recovery reset this pc point in time restore point fix reinstall", function (x) {
    var rows = [R.head("Recovery options"), R.button("Reset this PC", "Reset PC", function () {
      x.ui.dialog({ title: "Reset this PC", text: "A reset is a last resort. Back up your files first. Choose what to do.",
        choices: [{ value: "keep", label: "Keep my files (removes your apps and settings)" }, { value: "all", label: "Remove everything (your files are deleted too)" }],
        buttons: [{ label: "Next", main: true, fn: function (v) {
          var keep = v !== "all";
          G.setTimeout(function () {
            confirm(x.ui, keep ? "Ready to reset this PC" : "Warning: everything will be deleted",
              keep ? "Your apps and settings will be removed. Your own files stay." : "All your files, apps and settings will be deleted for good. There is no undo.",
              keep ? "Reset" : "Delete everything and reset", function () { x.ui.act("reset_pc", { keep: keep }); });
          }, 0);
        } }, { label: "Cancel" }] });
    }, "Choose to keep or remove your files"), R.head("Point-in-time restore"), R.note("Takes the PC back to an earlier time. Newer changes can be lost.")];
    if (!x.s.points.length) { rows.push(R.note("There are no restore points yet.")); }
    x.s.points.forEach(function (p) {
      rows.push(R.button(p.name, "Restore", function () {
        confirm(x.ui, "Restore this PC", "Go back to \"" + p.name + "\"? The PC will restart.", "Restore", function () { x.ui.act("point_use", { name: p.name }); });
      }));
    });
    rows.push(R.button("Make a restore point now", "Create", function () {
      x.ui.dialog({ title: "Create a restore point", text: "Give it a name you will know again.", input: "Before changes",
        buttons: [{ label: "Create", main: true, fn: function (v) { return x.ui.act("point_make", { name: v }).ok; } }, { label: "Cancel" }] });
    }));
    return rows;
  });
  page("system/troubleshoot", "Troubleshoot", "warning", "Fix common problems", "troubleshoot fix problem help broken", function (x) {
    return [R.head("Other troubleshooters")].concat(TROUBLE.map(function (t) {
      return R.button(t[1], "Run", function () { if (x.ui.act("troubleshoot", { what: t[0] }).ok) { x.ui.toast("Troubleshooter", t[1] + ": finished checking."); } });
    }));
  });
  page("system/about", "About", "info", "PC name, Windows version", "about pc name version windows specifications", function (x) {
    var sp = x.s.specs, d = sp && sp.disks;
    if (sp) {
      return [R.info("Device name", pcName(x.s)), R.head("Device info"),
        R.info("Storage", d.map(function (k) { return k.gb + " GB " + k.type; }).join(", ")), R.info("Graphics card", sp.gpu.name), R.info("Installed RAM", sp.ram.gb + " GB"),
        R.info("Processor", sp.cpu.name + ", " + sp.cpu.ghz.toFixed(2) + " GHz"), R.info("System type", sp.system),
        R.head("Windows info"), R.info("Edition", "Windows 11 Home (practice)"), R.info("Version", "26H2")];
    }
    return [R.info("Device name", pcName(x.s)), R.info("Edition", "Windows 11 Home (practice)"), R.info("Version", "26H2"), R.info("Storage", x.s.store.total + " GB")];
  });

  /* Bluetooth & devices */
  PAGES.bluetooth.rows = function () { return [R.sw("Bluetooth", "bluetooth", "Lets wireless devices connect")].concat(kidLinks("bluetooth")); };
  page("bluetooth/devices", "Devices", "bluetooth", "Add or remove devices", "bluetooth add device headphones speaker pair remove", function (x) {
    var st = x.body, s = x.s;
    var rows = [R.sw("Bluetooth", "bluetooth"), R.button("Add a Bluetooth device", "Add device", function () { st.adding = "bt"; x.redraw(); }, "", !s.set.bluetooth, true)];
    if (st.adding === "bt" && s.set.bluetooth) {
      var free = s.dev.found.bt.filter(function (n) { return !s.dev.bt.some(function (b) { return b.name === n; }); });
      rows.push(R.head("Found nearby"));
      if (!free.length) { rows.push(R.note("No new devices found.")); }
      free.forEach(function (n) { rows.push(R.button(n, "Pair", function () { x.ui.act("bt_pair", { name: n }); })); });
    }
    rows.push(R.head("Your devices"));
    if (!s.dev.bt.length) { rows.push(R.note("No devices yet.")); }
    s.dev.bt.forEach(function (b) {
      rows.push(R.button(b.name, "Remove", function () {
        confirm(x.ui, "Remove device", "Remove " + b.name + " from this PC?", "Yes", function () { x.ui.act("bt_remove", { name: b.name }); });
      }, b.on ? "Connected, battery " + b.battery + "%" : "Not connected"));
    });
    return rows;
  });
  page("bluetooth/printers", "Printers & scanners", "printer", "Add printers, print queue", "printer scanner add default queue test page", function (x) {
    var st = x.body, s = x.s;
    var rows = [R.button("Add a printer or scanner", "Add device", function () { st.adding = "printer"; x.redraw(); }, "", false, true)];
    if (st.adding === "printer") {
      var free = s.dev.found.printers.filter(function (n) { return !s.dev.printers.some(function (p) { return p.name === n; }); });
      rows.push(R.head("Found nearby"));
      if (!free.length) { rows.push(R.note("No new printers found.")); }
      free.forEach(function (n) { rows.push(R.button(n, "Add", function () { x.ui.act("printer_add", { name: n }); })); });
    }
    rows.push(R.head("Your printers"));
    s.dev.printers.forEach(function (p) { rows.push(R.link(p.name, "bluetooth/printers/" + p.name, p.def ? "Default printer" : "Ready", "printer")); });
    if (!s.dev.printers.length) { rows.push(R.note("No printers yet.")); }
    return rows;
  });
  function printerPage(name) {
    return { id: "bluetooth/printers/" + name, title: name, rows: function (x) {
      var p = x.s.dev.printers.filter(function (q) { return q.name === name; })[0];
      if (!p) { return [R.note("This printer is not on the PC.")]; }
      return [R.button(p.def ? "This is your default printer" : "Use this printer first", "Set as default", function () { x.ui.act("printer_default", { name: name }); }, "", p.def),
        R.link("Open print queue", "bluetooth/printers/" + name + "/queue", "See what is waiting to print", "list"),
        R.button("Check that the printer works", "Print test page", function () { if (x.ui.act("print", { file: "Test page", printer: name }).ok) { x.ui.toast("Printing", "Test page sent to " + name + "."); } })];
    } };
  }
  function queuePage(name) {
    return { id: "bluetooth/printers/" + name + "/queue", title: "Print queue", rows: function (x) {
      var jobs = x.s.dev.queue.filter(function (j) { return j.printer === name; });
      if (!jobs.length) { return [R.note("Nothing is waiting to print.")]; }
      return jobs.map(function (j) {
        return R.row(String(j.file).split("/").pop(), j.state === "paused" ? "Paused" : "Printing", function () {
          var p = j.state === "paused";
          return [keyed(x.ui.button("win-btn", p ? "Resume" : "Pause", function () { x.ui.act(p ? "queue_resume" : "queue_pause", { id: j.id }); }), "qp:" + j.id),
            keyed(x.ui.button("win-btn", "Cancel", function () { x.ui.act("queue_cancel", { id: j.id }); }), "qc:" + j.id)];
        });
      });
    } };
  }
  page("bluetooth/mouse", "Mouse", "mouse", "Buttons, pointer speed", "mouse primary button left right handed pointer speed", function () {
    return [R.choice("Primary mouse button", "mouse_main", [["left", "Left"], ["right", "Right"]]), R.slider("Mouse pointer speed", "pointer_speed", "")];
  });
  page("bluetooth/usb", "USB", "usb", "USB sticks", "usb stick drive eject remove safely", function (x) {
    if (!x.s.dev.usb) { return [R.note("No USB stick is plugged in.")]; }
    return [R.button("USB stick", "Eject", function () { if (x.ui.act("usb_eject").ok) { x.ui.toast("Safe to remove", "You can now take out the USB stick."); } }, "Eject before you pull it out")];
  });

  /* Network & internet */
  PAGES.network.rows = function (x) {
    var s = x.s;
    return [function (y) { var p = y.ui.el("p", "ws-card ws-status", netStatus(s)); return p; },
      R.sw("Wi-Fi", "wifi"), R.link("Wi-Fi", "network/wifi", "Networks and passwords", "wifi"), R.sw("Airplane mode", "airplane", "Turns off all wireless"),
      R.sw("Mobile hotspot", "hotspot", "Share this PC's internet with another device"), R.link("Advanced network settings", "network/advanced", "Network reset", "router")];
  };
  page("network/wifi", "Wi-Fi", "wifi", "Networks and passwords", "wifi wi-fi wireless network password connect forget internet airplane hotspot", function (x) {
    var rows = [R.sw("Wi-Fi", "wifi"), function (y) { return y.ui.el("p", "ws-card ws-status", netStatus(x.s)); }];
    if (x.s.net.wifi && x.s.net.router !== "ok") { rows.push(R.button("Turn the router off and on again", "Restart router", function () { x.ui.act("router_restart"); })); }
    rows.push(R.head("Networks"), function (y) { return wifiList(y, x.body.wifi || (x.body.wifi = {}), x.redraw); });
    return rows;
  });
  page("network/advanced", "Advanced network settings", "router", "Network reset", "network reset adapter advanced", function (x) {
    return [R.note("Network reset removes your network adapters and sets them up again. You must join Wi-Fi again and type the password. Try the troubleshooter first."),
      R.button("Network reset", "Reset now", function () {
        confirm(x.ui, "Network reset", "Reset the network? This PC will forget the Wi-Fi network it is using.", "Yes", function () {
          if (x.s.net.wifi) { x.ui.act("wifi_leave"); }
          x.ui.toast("Network reset", "Done. Join your Wi-Fi network again.");
        });
      }), R.link("Troubleshoot", "system/troubleshoot", "Try this first", "warning")];
  });

  /* Personalization */
  page("personalisation/background", "Background", "file-image", "Desktop picture", "background wallpaper picture desktop", function (x) { return [R.choice("Personalize your background", "background", pics(x.s))]; });
  page("personalisation/colors", "Colors", "palette", "Light or dark, accent colour", "colors colours color colour dark light mode accent theme", function (x) {
    return [R.choice("Choose your mode", "theme", [["light", "Light"], ["dark", "Dark"]]), R.row("Accent color", cap(x.s.set.accent), function () {
      var g = x.ui.el("div", "ws-swatches");
      g.setAttribute("role", "group"); g.setAttribute("aria-label", "Accent color");
      ACCENTS.forEach(function (a) {
        var b = x.ui.button("ws-swatch ws-swatch--" + a, "", function () { setKey(x.ui, "accent", a); });
        b.setAttribute("aria-label", cap(a)); b.title = cap(a);
        b.setAttribute("aria-pressed", String(x.s.set.accent === a));
        if (x.s.set.accent === a) { b.appendChild(x.ui.icon("check")); }
        g.appendChild(keyed(b, "a:" + a));
      });
      return g;
    })];
  });
  page("personalisation/lockscreen", "Lock screen", "lock", "Picture when the PC is locked", "lock screen picture", function (x) { return [R.choice("Personalize your lock screen", "lock_picture", pics(x.s))]; });
  page("personalisation/start", "Start", "start", "Size and sections", "start menu size pinned recent all sections", function () {
    return [R.choice("Start menu size", "start_size", [["auto", "Automatic (default)"], ["small", "Small"], ["large", "Large"]]),
      R.sw("Pinned", "start_pinned", "Show the Pinned section"), R.sw("Recent", "start_recent", "Show the Recent section"), R.sw("All", "start_all", "Show the All section")];
  });
  page("personalisation/taskbar", "Taskbar", "desktop", "Alignment, position, size", "taskbar alignment position size hide behaviors left center bottom top", function () {
    return [R.head("Taskbar behaviors"), R.choice("Taskbar alignment", "taskbar_align", [["center", "Center"], ["left", "Left"]]),
      R.choice("Taskbar position", "taskbar_side", [["bottom", "Bottom"], ["top", "Top"], ["left", "Left"], ["right", "Right"]]),
      R.sw("Small taskbar size", "taskbar_small"), R.sw("Automatically hide the taskbar", "taskbar_hide", "Point at or tap the edge to show it")];
  });
  page("personalisation/themes", "Themes", "palette", "Ready-made looks", "themes look", function (x) {
    var themes = WC.own(x.s, "themes") || [["Moonlight (light)", "light", "blue", "moon"], ["Night show (dark)", "dark", "purple", "stars"], ["Snack bar", "light", "orange", "popcorn"]];
    return themes.map(function (t) {
      return R.button(t[0], "Use", function () {
        [["theme", t[1]], ["accent", t[2]], ["background", t[3]]].forEach(function (c) { if (x.ui.pc.s.set[c[0]] !== c[1]) { setKey(x.ui, c[0], c[1]); } });
      }, "Mode, accent colour and background");
    });
  });

  /* Apps */
  page("apps/installed", "Installed apps", "apps", "Uninstall or open apps", "installed apps uninstall remove programs", function (x) {
    var s = x.s;
    return [function (y) {
      var box = y.ui.el("div", "ws-list"), find = y.ui.el("input", "win-input ws-find"), list = y.ui.el("div", "ws-list");
      find.type = "search"; find.placeholder = "Search apps"; find.autocomplete = "off"; find.setAttribute("aria-label", "Search apps");
      find.value = x.body.appq || "";
      keyed(find, "appq");
      function show() {
        empty(list);
        var q = (x.body.appq || "").toLowerCase();
        var ids = appsOn(s).filter(function (a) { return y.ui.appName(a).toLowerCase().indexOf(q) >= 0; }).sort(function (a, b) { return y.ui.appName(a).localeCompare(y.ui.appName(b)); });
        if (!ids.length) { list.appendChild(y.ui.el("p", "ws-note", "No apps found.")); }
        ids.forEach(function (a) {
          var row = y.ui.el("div", "ws-row");
          row.appendChild(y.ui.icon(y.ui.appIcon(a)));
          var t = y.ui.el("div", "ws-row-text"); t.appendChild(y.ui.el("span", "ws-row-label", y.ui.appName(a))); row.appendChild(t);
          var more = y.ui.button("win-btn ws-more", "", function () {
            y.ui.menu([{ label: "Open", icon: "open", fn: function () { y.ui.act("open", { app: a }); } },
              { label: "Uninstall", icon: "delete", off: Run.APPS[a].fixed, fn: function () {
                confirm(y.ui, "Uninstall", "Uninstall " + y.ui.appName(a) + " and its information?", "Uninstall", function () { y.ui.act("uninstall", { app: a }); });
              } }], more);
          });
          more.appendChild(y.ui.icon("more"));
          more.setAttribute("aria-label", "More options for " + y.ui.appName(a));
          more.title = "More";
          row.appendChild(keyed(more, "m:" + a));
          list.appendChild(row);
        });
      }
      find.addEventListener("input", function () { x.body.appq = find.value; show(); });
      show();
      box.appendChild(find); box.appendChild(list);
      return box;
    }];
  });
  page("apps/default", "Default apps", "open", "Which app opens each file type", "default apps file type ending txt jpg png mp3 mp4 pdf open with", function (x) {
    return [R.note("Choose which app opens each kind of file.")].concat(Object.keys(OPENERS).map(function (ext) {
      return R.row("." + ext + " files", "", function () {
        var opts = OPENERS[ext].filter(function (a) { return x.s.apps[a].on; }).map(function (a) { return [a, x.ui.appName(a)]; });
        return select(x.ui, "App for ." + ext + " files", x.s.set["default_" + ext], opts, function (v) { x.ui.act("default_app", { ext: ext, app: v }); }, "d:" + ext);
      });
    }));
  });
  page("apps/startup", "Startup", "power", "Apps that start when you sign in", "startup start up boot sign in slow impact", function (x) {
    return [R.note("Apps that start by themselves can make the PC slower to get going.")].concat(appsOn(x.s).filter(function (a) { return !Run.APPS[a].fixed; }).map(function (a) {
      var m = Run.APPS[a].mem, name = x.ui.appName(a);
      return R.row(name, (m >= 200 ? "High" : m >= 100 ? "Medium" : "Low") + " impact", function () {
        return toggle(x.ui, name, x.s.apps[a].startup, function (v) { x.ui.act("startup", { app: a, on: v }); }, "u:" + a);
      });
    }));
  });

  /* Accounts */
  function meKind(s) { var a = s.accounts.filter(function (q) { return q.name === s.user; })[0]; return a && a.kind === "standard" ? "Standard User" : "Administrator"; }
  page("accounts/info", "Your info", "person", "Your name and account type", "your info account name picture", function (x) {
    return [R.info("Name", x.s.user), R.info("Account type", meKind(x.s))];
  });
  page("accounts/signin", "Sign-in options", "key", "PIN, when to ask again", "sign in options pin password change require again lock", function (x) {
    return [R.head("Ways to sign in"), R.button("PIN (Windows Hello)", "Change PIN", function () {
      var box = x.ui.el("div", "ws-form"), a = x.ui.el("input", "win-input ws-pass"), b = x.ui.el("input", "win-input ws-pass"), err = x.ui.el("p", "ws-error");
      [[a, "New PIN"], [b, "Confirm PIN"]].forEach(function (p) {
        var lab = x.ui.el("label", "ws-field");
        p[0].type = "text"; p[0].inputMode = "numeric"; p[0].autocomplete = "off"; p[0].maxLength = 12;
        lab.appendChild(x.ui.el("span", "", p[1])); lab.appendChild(p[0]); box.appendChild(lab);
      });
      err.setAttribute("role", "alert");
      box.appendChild(err);
      x.ui.dialog({ title: "Change your PIN", text: "This is for the practice PC only. Do not type a PIN you really use.", node: box,
        buttons: [{ label: "OK", main: true, fn: function () {
          if (a.value !== b.value) { err.textContent = "The two PINs do not match."; return false; }
          var r = x.ui.act("pin_set", { pin: a.value });
          if (!r.ok) { err.textContent = r.message; return false; }
          x.ui.toast("Sign-in options", "Your PIN was changed.");
        } }, { label: "Cancel" }] });
    }, "A short number to sign in to this PC"),
    R.head("Additional settings"), R.choice("If you've been away, when should Windows require you to sign in again?", "lock_away", [["every", "Every time"], ["never", "Never"]])];
  });
  var KINDS = [{ value: "standard", label: "Standard User" }, { value: "administrator", label: "Administrator" }];
  page("accounts/others", "Other users", "people", "Add or change accounts", "other users add account type administrator standard remove family", function (x) {
    var rows = [R.button("Add other user", "Add account", function () {
      var box = x.ui.el("div", "ws-form"), name = x.ui.el("input", "win-input"), kind = x.ui.el("select", "ws-select"), err = x.ui.el("p", "ws-error");
      name.type = "text"; name.autocomplete = "off";
      KINDS.forEach(function (k) { var o = x.ui.el("option", "", k.label); o.value = k.value; kind.appendChild(o); });
      [["Name", name], ["Account type", kind]].forEach(function (p) {
        var lab = x.ui.el("label", "ws-field"); lab.appendChild(x.ui.el("span", "", p[0])); lab.appendChild(p[1]); box.appendChild(lab);
      });
      err.setAttribute("role", "alert");
      box.appendChild(err);
      x.ui.dialog({ title: "Add account", node: box, buttons: [{ label: "Add", main: true, fn: function () {
        var r = x.ui.act("account_add", { name: name.value, kind: kind.value });
        if (!r.ok) { err.textContent = r.message; return false; }
      } }, { label: "Cancel" }] });
    }, "", false, true)];
    x.s.accounts.filter(function (a) { return a.name !== x.s.user; }).forEach(function (a) {
      rows.push(R.row(a.name, a.kind === "administrator" ? "Administrator" : "Standard User", function () {
        var change = x.ui.button("win-btn", "Change account type", function () {
          x.ui.dialog({ title: "Change account type", text: "Account: " + a.name, choices: a.kind === "standard" ? KINDS : [KINDS[1], KINDS[0]],   // the present type is ticked
            buttons: [{ label: "OK", main: true, fn: function (v) { x.ui.act("account_kind", { name: a.name, kind: v }); } }, { label: "Cancel" }] });
        });
        var rm = x.ui.button("win-btn", "Remove", function () {
          confirm(x.ui, "Delete account and data?", "Removing " + a.name + " also deletes their files on this PC.", "Delete account and data", function () { x.ui.act("account_remove", { name: a.name }); });
        });
        change.setAttribute("aria-label", "Change account type for " + a.name);
        rm.setAttribute("aria-label", "Remove " + a.name);
        return [keyed(change, "k:" + a.name), keyed(rm, "x:" + a.name)];
      }));
    });
    return rows;
  });
  page("accounts/backup", "Windows backup", "cloud", "Save copies of your folders", "windows backup folders onedrive cloud copy", function (x) {
    var picks = x.body.backup || (x.body.backup = {});
    if (picks.Documents === undefined) {
      BACKUP.forEach(function (f) { picks[f] = x.s.backup.folders.length ? x.s.backup.folders.indexOf(f) >= 0 : f === "Documents" || f === "Pictures" || f === "Desktop"; });
    }
    return [R.note(x.s.backup.done ? "Your last backup finished." : "You have not backed up yet."), R.head("Folders")].concat(BACKUP.map(function (f) {
      return function (y) {
        var lab = y.ui.el("label", "ws-tick"), box = y.ui.el("input");
        box.type = "checkbox"; box.checked = !!picks[f];
        box.addEventListener("change", function () { picks[f] = box.checked; });
        keyed(box, "bk:" + f);
        lab.appendChild(box); lab.appendChild(y.ui.el("span", "ws-row-label", f));
        return lab;
      };
    }), [R.button("Back up the ticked folders", "Back up", function () {
      if (x.ui.act("backup_run", { folders: BACKUP.filter(function (f) { return picks[f]; }) }).ok) { x.ui.toast("Windows backup", "Your folders were backed up."); }
    }, "Needs the internet", false, true)]);
  });

  /* Time & language */
  page("time/date", "Date & time", "clock-line", "Time and date", "date time clock automatically zone", function () {
    return [R.sw("Set time automatically", "time_auto"), R.info("Date and time", "Monday 12 October 2026, 15:40")];
  });
  page("time/language", "Language & region", "language", "Display language", "language region display", function () {
    return [R.choice("Windows display language", "language", Run.KEYS.language.values.map(function (v) { return [v, v]; }), "The practice PC keeps its words in English")];
  });
  page("time/typing", "Typing", "keyboard", "Spelling help", "typing spelling spell check autocorrect", function () { return [R.sw("Highlight misspelled words", "spell")]; });
  page("time/speech", "Speech", "microphone", "Voice typing", "speech voice typing microphone", function () { return [R.note("Press Win+H to open voice typing. On this practice PC your microphone is never used.")]; });

  PAGES.gaming.rows = function (x) { return [R.note(WC.own(x.s, "gaming") || "Game Mode and controller settings live here on a real PC. There is nothing to change on the work PC at Moonlight Cinema.")]; };

  /* Accessibility */
  page("accessibility/textsize", "Text size", "view", "Make words bigger", "text size bigger larger font", function (x) {
    var cur = x.s.set.text_size, want = x.body.textSize === undefined ? cur : x.body.textSize;
    return [function (y) {
      var p = y.ui.el("p", "ws-card ws-sample", WC.own(x.s, "sample") || "Sample: The film starts at eight o'clock.");
      p.style.fontSize = (14 * (1 + (want - 100) / 200) / (1 + (cur - 100) / 200)) + "px";
      x.body.sample = p;
      return p;
    }, R.row("Text size", "Move the slider, then select Apply", function () {
      var box = range(x.ui, "Text size", want, 100, 225, "%", function (v) { x.body.textSize = v; x.redraw(); }, "textsize");
      box.firstChild.addEventListener("input", function () { x.body.textSize = Number(box.firstChild.value); apply.disabled = x.body.textSize === cur; });
      var apply = keyed(x.ui.button("win-btn win-btn--main", "Apply", function () {
        var v = x.body.textSize === undefined ? cur : x.body.textSize;
        x.body.textSize = undefined;
        setKey(x.ui, "text_size", v);
      }), "applytext");
      apply.disabled = want === cur;
      return [box, apply];
    })];
  });
  page("accessibility/effects", "Visual effects", "sun", "Extra information", "visual effects animation transparency scroll bars", function () {
    return [R.note("Here a real PC lets you turn off animations and see-through effects. The practice PC follows your own device's reduced motion setting.")];
  });
  page("accessibility/pointer", "Mouse pointer and touch", "mouse", "Bigger pointer", "mouse pointer size cursor touch bigger", function (x) {
    return [R.slider("Size", "pointer_size", ""), function (y) {
      var box = y.ui.el("div", "ws-card ws-pointer");
      box.appendChild(y.ui.el("span", "ws-row-desc", "Preview"));
      var img = y.ui.el("span", "ws-pointer-pic");
      img.style.width = img.style.height = (20 + (x.s.set.pointer_size - 1) * 4) + "px";
      img.innerHTML = arrowSvg("100%");
      box.appendChild(img);
      return box;
    }];
  });
  page("accessibility/magnifier", "Magnifier", "magnifier", "Zoom in on the screen", "magnifier zoom enlarge see", function () {
    return [R.sw("Magnifier", "magnifier", "Win+Plus turns it on, Win+Esc turns it off"), R.slider("Zoom level", "zoom", "%")];
  });
  page("accessibility/colorfilters", "Color filters", "palette", "Help to tell colours apart", "color colour filters greyscale grayscale red green blind", function () {
    return [R.choice("Color filters", "colour_filter", FILTERS)];
  });
  page("accessibility/contrast", "Contrast themes", "moon", "Strong colours that stand out", "contrast themes high contrast night sky desert", function () {
    return [R.choice("Contrast themes", "contrast", CONTRASTS, "Choose None to go back")];
  });
  page("accessibility/narrator", "Narrator", "narrator", "Reads the screen aloud", "narrator screen reader read aloud blind", function () {
    return [R.sw("Narrator", "narrator", "Win+Ctrl+Enter"), R.note("The practice Narrator makes no sound. It shows the words it would say.")];
  });
  page("accessibility/audio", "Audio", "volume", "Mono audio", "audio mono sound ear", function () { return [R.sw("Mono audio", "mono", "Plays the same sound in both ears"), R.link("Sound", "system/sound", "Volume and output", "volume")]; });
  page("accessibility/captions", "Captions", "captions", "Words for sounds", "captions subtitles live deaf hearing", function () { return [R.sw("Live captions", "captions", "Shows spoken words at the top of the screen")]; });
  page("accessibility/speech", "Speech", "microphone", "Voice typing", "speech voice access typing", function () { return [R.note("Press Win+H to type by voice. On this practice PC your microphone is never used.")]; });
  page("accessibility/keyboard", "Keyboard", "keyboard", "Sticky keys, on-screen keyboard", "keyboard sticky keys on-screen onscreen", function () {
    return [R.sw("Sticky keys", "sticky", "Press shortcut keys one at a time"), R.sw("On-screen keyboard", "onscreen_keyboard", "Type by clicking or tapping")];
  });
  page("accessibility/mouse", "Mouse", "mouse", "Speed and buttons", "mouse keys speed", function () { return [R.link("Mouse", "bluetooth/mouse", "Primary button and pointer speed", "mouse")]; });

  /* Privacy & security */
  PAGES.privacy.rows = function (x) {
    return [R.head("Security"), R.button("Windows Security", "Open Windows Security", function () { x.ui.act("open", { app: "security" }); }, "Virus protection and firewall"),
      R.head("App permissions")].concat(kidLinks("privacy"));
  };
  function permPage(what, title, icon) {
    page("privacy/" + what, title, icon, "Which apps may use it", what + " permission access apps privacy", function (x) {
      var p = x.s.perm[what], name = title + " access";
      function ctl(label, on, args, key, off) {
        return function () {
          if (!CAN_PERM) { return x.ui.el("span", "ws-value", onOff(on)); }
          return toggle(x.ui, label, on, function (v) { args.on = v; x.ui.act("perm", args); }, key, off);
        };
      }
      var rows = [R.row(name, "Turn off to stop every app using it", ctl(name, p.on, { what: what }, "p:all")), R.head("Let apps access your " + what)];
      Object.keys(p.apps).filter(function (a) { return x.s.apps[a].on; }).forEach(function (a) {
        rows.push(R.row(x.ui.appName(a), "", ctl(x.ui.appName(a), p.on && p.apps[a], { what: what, app: a }, "p:" + a, !p.on)));
      });
      return rows;
    });
  }
  permPage("location", "Location", "pc"); permPage("camera", "Camera", "camera"); permPage("microphone", "Microphone", "microphone");
  page("privacy/search", "Search permissions", "search", "What search looks at", "search permissions history safesearch", function () {
    return [R.note("Here a real PC lets you choose what search may show, such as SafeSearch and your search history.")];
  });

  /* Windows Update */
  PAGES.update.rows = function (x) {
    var s = x.s, u = s.upd, st = x.body;
    var restart = u.list.some(function (i) { return i.state === "restart"; }), ready = u.list.some(function (i) { return i.state === "ready"; });
    var head = st.checking ? "Checking for updates…" : u.paused ? "Updates are paused for " + u.paused + (u.paused === 1 ? " week" : " weeks")
      : restart ? "Restart needed to finish installing" : !u.checked ? "Check to see if there are new updates" : ready ? "Updates are ready to install" : "You're up to date";
    var rows = [function (y) {
      var box = y.ui.el("div", "ws-card ws-update"), h = y.ui.el("p", "ws-row-label", head);
      h.setAttribute("role", "status");
      if (st.checking) { box.appendChild(y.ui.el("span", "ws-spin")); }
      box.appendChild(h);
      function btn(text, fn, key) { box.appendChild(keyed(y.ui.button("win-btn win-btn--main", text, fn), key)); }
      if (restart) { btn("Restart now", function () { y.ui.act("restart"); }, "upd"); }
      else if (u.paused) { btn("Resume updates", function () { y.ui.act("update_resume"); }, "upd"); }
      else if (u.checked && ready) { btn("Download & install", function () { y.ui.act("update_install"); }, "upd"); }
      else {
        btn("Check for updates", function () {
          if (st.checking) { return; }
          st.checking = true; x.redraw();
          G.setTimeout(function () { st.checking = false; if (y.ui.pc.s.power === "on") { y.ui.act("update_check"); } x.redraw(); }, 900);
        }, "upd");
      }
      return box;
    }];
    if (u.checked) {
      u.list.forEach(function (i) { rows.push(R.info(i.name, i.state === "ready" ? "Ready to download" : i.state === "restart" ? "Restart needed" : "Installed")); });
    }
    if (!u.paused) {
      rows.push(R.row("Pause updates", "Updates start again after this", function () {
        var sel = select(x.ui, "Pause for", st.weeks || 1, [1, 2, 3, 4, 5].map(function (n) { return [n, n + (n === 1 ? " week" : " weeks")]; }), function (v) { st.weeks = v; x.redraw(); }, "weeks");
        return [sel, keyed(x.ui.button("win-btn", "Pause updates", function () { x.ui.act("update_pause", { weeks: st.weeks || 1 }); }), "pause")];
      }));
    }
    rows.push(R.link("Advanced options", "update/advanced", "Active hours", "settings"), R.link("Update history", "update/history", "What was installed", "history"));
    return rows;
  };
  page("update/advanced", "Advanced options", "settings", "", "active hours advanced restart", function () {
    return [R.choice("Active hours", "update_hours", [["auto", "Adjust automatically"], ["manual", "Set manually (08:00 to 17:00)"]], "Windows will not restart by itself while you are busy")];
  });
  page("update/history", "Update history", "history", "", "update history installed", function (x) {
    var done = x.s.upd.list.filter(function (i) { return i.state !== "ready"; });
    return done.length ? done.map(function (i) { return R.info(i.name, i.state === "restart" ? "Restart needed" : "Installed"); }) : [R.note("No updates have been installed yet.")];
  });

  function resolve(id) {
    var m, hit;
    if (PAGES[id]) { return PAGES[id]; }
    m = /^bluetooth\/printers\/([^\/]+)(\/queue)?$/.exec(id || "");
    if (m) { return m[2] ? queuePage(m[1]) : printerPage(m[1]); }
    hit = ORDER.filter(function (k) { return k.split("/").pop() === id; })[0];
    return hit ? PAGES[hit] : PAGES.home;
  }
  function catOf(p) { return p.id.split("/")[0]; }
  function crumbs(p) {
    var parts = p.id.split("/"), out = [], i;
    for (i = 1; i <= parts.length; i++) { out.push(resolve(parts.slice(0, i).join("/"))); }
    return out;
  }

  /* Search over every page and the names of its settings */
  var index = null;
  function buildIndex() {
    var out = [];
    ORDER.forEach(function (id) {
      var p = PAGES[id];
      if (id === "home") { return; }
      out.push({ page: id, name: p.title, words: (p.title + " " + p.words).toLowerCase() });
    });
    [["system/display", ["Brightness", "Night light", "Scale", "Display resolution", "Multiple displays"]], ["system/sound", ["Volume", "Mute", "Mono audio"]],
      ["system/notifications", ["Do not disturb"]], ["system/power", ["Energy saver", "Sleep", "Screen timeout"]], ["system/storage", ["Storage Sense", "Cleanup recommendations"]],
      ["system/multitasking", ["Snap windows"]], ["system/clipboard", ["Clipboard history"]], ["system/recovery", ["Reset this PC", "Point-in-time restore"]],
      ["bluetooth/devices", ["Bluetooth", "Add device"]], ["bluetooth/mouse", ["Primary mouse button", "Mouse pointer speed"]], ["network/wifi", ["Airplane mode", "Mobile hotspot"]],
      ["personalisation/colors", ["Choose your mode", "Dark mode", "Accent color"]], ["personalisation/taskbar", ["Taskbar alignment", "Taskbar position"]],
      ["accounts/signin", ["Change PIN"]], ["update", ["Check for updates", "Pause updates"]], ["accessibility/keyboard", ["Sticky keys", "On-screen keyboard"]],
      ["accessibility/captions", ["Live captions"]]].forEach(function (g) {
      g[1].forEach(function (name) { out.push({ page: g[0], name: name, words: name.toLowerCase(), setting: true }); });
    });
    return out;
  }
  function searchFor(q) {
    var words = q.toLowerCase().split(/\s+/).filter(Boolean);
    if (!words.length) { return []; }
    if (!index) { index = buildIndex(); }
    return index.filter(function (e) {
      return words.every(function (w) { return e.words.split(/\s+/).some(function (t) { return t.indexOf(w) === 0; }); });
    }).sort(function (a, b) {
      return (b.name.toLowerCase().indexOf(words[0]) === 0) - (a.name.toLowerCase().indexOf(words[0]) === 0);
    }).slice(0, 12);
  }

  /* ---------- 3. The Settings app ---------- */

  function signature(s) {
    return JSON.stringify([s.set, s.dev, s.net, s.upd, s.apps, s.store, s.focus, s.accounts, s.points, s.backup.done, s.pin, s.perm, s.user]);
  }

  WC.app("settings", {
    title: "Settings", icon: "settings", w: 720, h: 500,
    make: function (win, body, ui) {
      var app = ui.el("div", "ws-app"), side = ui.el("nav", "ws-side"), main = ui.el("div", "ws-main");
      side.setAttribute("aria-label", "Settings categories");
      var who = ui.el("p", "ws-who"); who.appendChild(ui.icon("person")); who.appendChild(ui.el("span", "", ui.pc.s.user));
      var find = ui.el("input", "win-input ws-search");
      find.type = "search"; find.placeholder = "Find a setting"; find.autocomplete = "off"; find.setAttribute("aria-label", "Find a setting");
      var nav = ui.el("div", "ws-nav"), results = ui.el("div", "ws-results");
      results.hidden = true;
      CATS.forEach(function (c) {
        var b = ui.button("ws-cat", "", function () { go(c[0]); });
        b.appendChild(ui.icon(c[2])); b.appendChild(ui.el("span", "", c[1]));
        b.setAttribute("data-cat", c[0]);
        nav.appendChild(keyed(b, "cat:" + c[0]));
      });
      side.appendChild(who); side.appendChild(find); side.appendChild(results); side.appendChild(nav);
      var bar = ui.el("div", "ws-crumbs"), content = ui.el("div", "ws-content");
      main.appendChild(bar); main.appendChild(content);
      app.appendChild(side); app.appendChild(main);
      body.appendChild(app);
      var st = body.ws = { app: app, side: side, main: main, find: find, nav: nav, results: results, bar: bar, content: content, shown: null, sig: "", seen: "", timer: null, sent: "", data: {}, win: win };

      function go(id) {
        G.clearTimeout(st.timer);
        find.value = ""; showResults();
        app.classList.remove("is-found");
        var had = body.contains(DOC.activeElement);
        ui.act("open", { app: "settings", page: id });
        if (had && (!body.contains(DOC.activeElement) || !DOC.activeElement.offsetParent)) {
          focus(id === "list" ? nav.querySelector("button") : content.querySelector("h2"));
        }
      }
      st.go = go;
      function send() {
        G.clearTimeout(st.timer);
        var t = find.value.trim();
        if (t && t !== st.sent) { st.sent = t; ui.act("search", { text: t, where: "settings" }); }
      }
      function showResults() {
        var q = find.value.trim();
        results.hidden = !q; nav.hidden = !!q;
        empty(results);
        if (!q) { return; }
        var hits = searchFor(q);
        if (!hits.length) { results.appendChild(ui.el("p", "ws-note", "No results for \"" + q + "\".")); return; }
        hits.forEach(function (h, i) {
          var p = PAGES[h.page], b = ui.button("ws-cat ws-hit", "", function () { send(); go(h.page); });
          b.appendChild(ui.icon(p.icon));
          var t = ui.el("span", "ws-row-text");
          t.appendChild(ui.el("span", "ws-row-label", h.name));
          if (h.setting || h.page.indexOf("/") > 0) { t.appendChild(ui.el("span", "ws-row-desc", h.setting ? p.title : PAGES[h.page.split("/")[0]].title)); }
          b.appendChild(t);
          results.appendChild(keyed(b, "hit:" + i));
        });
      }
      st.showResults = showResults;
      find.addEventListener("input", function () { st.sent = ""; showResults(); G.clearTimeout(st.timer); st.timer = G.setTimeout(send, 900); });
      find.addEventListener("keydown", function (e) {
        var first = results.querySelector("button");
        if (e.key === "Enter") { e.preventDefault(); send(); first = results.querySelector("button"); if (first) { first.click(); } }
        else if (e.key === "ArrowDown" && first) { e.preventDefault(); focus(first); }
        else if (e.key === "Escape" && find.value) { e.preventDefault(); e.stopPropagation(); find.value = ""; showResults(); }
      });
      st.draw = function () {
        var s = ui.pc.s, w = st.win, id = w.data.page, p = resolve(id), list = !id || id === "list";
        var key = p.id + (list ? "|list" : "");
        st.app.classList.toggle("is-list", list);
        Array.prototype.forEach.call(nav.children, function (b) {
          if (b.getAttribute("data-cat") === catOf(p)) { b.setAttribute("aria-current", "page"); } else { b.removeAttribute("aria-current"); }
        });
        if (st.shown !== key) {
          st.shown = key; st.sig = "";
          st.data = {};
          content.scrollTop = 0;
        }
        var sig = signature(s);
        if (sig === st.sig) { return; }
        st.sig = sig;
        var x = { ui: ui, s: s, go: go, body: st.data, redraw: function () { if (st.data === x.body) { st.sig = ""; st.draw(); } } };
        refill(bar, function () {
          if (p.id !== "home" || !list) {
            var back = ui.button("ws-back", "", function () {
              var c = crumbs(p);
              go(c.length > 1 ? c[c.length - 2].id : "list");
            });
            back.appendChild(ui.icon("back")); back.setAttribute("aria-label", "Back"); back.title = "Back";
            if (p.id.indexOf("/") < 0) { back.className += " ws-back--top"; }
            bar.appendChild(keyed(back, "back"));
          }
          var c = crumbs(p);
          c.forEach(function (q, i) {
            if (i < c.length - 1) {
              bar.appendChild(keyed(ui.button("ws-crumb", q.title, function () { go(q.id); }), "cr:" + q.id));
              bar.appendChild(ui.icon("chevron-right"));
            }
          });
          var h = ui.el("h2", "ws-title", p.title); h.tabIndex = -1; bar.appendChild(h);
        }, function () { return bar.querySelector("h2"); });
        refill(content, function () {
          p.rows(x).forEach(function (r) { content.appendChild(r(x)); });
        }, function () { return bar.querySelector("h2"); });
      };
    },
    update: function (win, body, ui) {
      var st = body.ws;
      st.win = win;
      var q = win.data.search || "";
      if (q !== st.seen) {
        st.seen = q;
        if (q && st.find.value.trim() !== q.trim()) { st.find.value = q; st.sent = q.trim(); st.showResults(); st.app.classList.add("is-found"); }
      }
      if (win.data.page !== st.lastPage) { st.lastPage = win.data.page; st.app.classList.remove("is-found"); }
      st.draw();
    },
    close: function (win, body) { if (body.ws) { G.clearTimeout(body.ws.timer); } }
  });

  /* ---------- 4. Quick settings ---------- */

  function quickDraw(body, ui) {
    var st = body.q, s = ui.pc.s, x = { ui: ui, s: s };
    function view(name) { st.view = name; redraw(); focus(body.querySelector("button")); }
    function redraw() { st.sig = ""; quickDraw(body, ui); }
    var sig = st.view + signature(s);
    if (sig === st.sig) { return; }
    st.sig = sig;
    refill(body, function () {
      function head(title) {
        var h = ui.el("div", "ws-q-head"), b = ui.button("ws-back", "", function () { view("main"); });
        b.appendChild(ui.icon("back")); b.setAttribute("aria-label", "Back"); b.title = "Back";
        h.appendChild(keyed(b, "qback")); h.appendChild(ui.el("h2", "", title)); body.appendChild(h);
      }
      function settings(page) { ui.closeAll(); ui.act("open", { app: "settings", page: page }); }
      if (st.view === "wifi") {
        head("Wi-Fi");
        body.appendChild(wifiList(x, st.wifi, redraw));
        body.appendChild(keyed(ui.button("win-btn", "More Wi-Fi settings", function () { settings("network/wifi"); }), "morewifi"));
        return;
      }
      if (st.view === "access") {
        head("Accessibility");
        [["Magnifier", "magnifier"], ["Narrator", "narrator"], ["Live captions", "captions"], ["Sticky keys", "sticky"], ["On-screen keyboard", "onscreen_keyboard"], ["Mono audio", "mono"]].forEach(function (a) {
          body.appendChild(R.sw(a[0], a[1])(x));
        });
        body.appendChild(R.choice("Color filters", "colour_filter", FILTERS)(x));
        body.appendChild(R.choice("Contrast themes", "contrast", CONTRASTS)(x));
        return;
      }
      if (st.view === "project") {
        head("Project");
        MODES.forEach(function (m) {
          var b = ui.button("ws-cat", "", function () { if (s.set.display_mode !== m[0]) { setKey(ui, "display_mode", m[0]); } });
          b.appendChild(ui.icon(s.set.display_mode === m[0] ? "check" : "screens")); b.appendChild(ui.el("span", "", m[1]));
          b.setAttribute("aria-pressed", String(s.set.display_mode === m[0]));
          body.appendChild(keyed(b, "pm:" + m[0]));
        });
        if (!s.dev.screen2) { body.appendChild(ui.el("p", "ws-note", "No second screen is plugged in.")); }
        return;
      }
      var grid = ui.el("div", "ws-q-grid");
      function tile(label, icon, on, fn, key, more) {
        var cell = ui.el("div", "ws-q-cell"), row = ui.el("div", "ws-q-pair"), b = ui.button("ws-q-btn", "", fn);
        b.appendChild(ui.icon(icon));
        if (on !== null) { b.setAttribute("aria-pressed", String(!!on)); }
        b.setAttribute("aria-label", label);
        row.appendChild(keyed(b, key));
        if (more) {
          var m = ui.button("ws-q-more", "", more[1]);
          m.appendChild(ui.icon("chevron-right")); m.setAttribute("aria-label", more[0]); m.title = more[0];
          row.appendChild(keyed(m, key + ":more"));
        }
        cell.appendChild(row); cell.appendChild(ui.el("span", "ws-q-label", label));
        grid.appendChild(cell);
      }
      function flip(k) { return function () { setKey(ui, k, !s.set[k]); }; }
      tile("Wi-Fi", s.set.wifi ? "wifi" : "wifi-off", s.set.wifi, flip("wifi"), "q:wifi", ["Manage Wi-Fi connections", function () { view("wifi"); }]);
      tile("Bluetooth", "bluetooth", s.set.bluetooth, flip("bluetooth"), "q:bt");
      tile("Airplane mode", "airplane", s.set.airplane, flip("airplane"), "q:air");
      tile("Energy saver", "energy", s.set.energy_saver, flip("energy_saver"), "q:energy");
      tile("Night light", "moon", s.set.night_light, flip("night_light"), "q:night");
      tile("Accessibility", "accessibility", null, function () { view("access"); }, "q:access");
      tile("Live captions", "captions", s.set.captions, flip("captions"), "q:captions");
      tile("Project", "project", s.set.display_mode !== "pc", function () { view("project"); }, "q:project");
      tile("Mobile hotspot", "router", s.set.hotspot, flip("hotspot"), "q:hotspot");
      body.appendChild(grid);
      function slide(icon, label, key, mute) {
        var row = ui.el("div", "ws-q-slide"), lead;
        if (mute) {
          var muted = s.set.mute || !s.set.volume;
          lead = ui.button("ws-q-mute", "", function () { setKey(ui, "mute", !s.set.mute); });
          lead.appendChild(ui.icon(muted ? "volume-mute" : "volume"));
          lead.setAttribute("aria-label", "Mute");
          lead.setAttribute("aria-pressed", String(!!s.set.mute));
          lead.title = s.set.mute ? "Unmute" : "Mute";
          keyed(lead, "q:mute");
        } else { lead = ui.el("span", "ws-q-mute"); lead.appendChild(ui.icon(icon)); }
        row.appendChild(lead);
        row.appendChild(range(ui, label, s.set[key], 0, 100, "", function (v) { setKey(ui, key, v); }, "q:" + key));
        body.appendChild(row);
      }
      slide("brightness", "Brightness", "brightness");
      slide("volume", "Volume", "volume", true);
      var foot = ui.el("div", "ws-q-foot"), bat = ui.el("span", "ws-q-bat");
      bat.appendChild(ui.icon("battery")); bat.appendChild(ui.el("span", "", "82%"));
      var gear = ui.button("ws-q-mute", "", function () { settings("home"); });
      gear.appendChild(ui.icon("settings")); gear.setAttribute("aria-label", "Settings"); gear.title = "All settings";
      foot.appendChild(bat); foot.appendChild(keyed(gear, "q:settings"));
      body.appendChild(foot);
    });
  }
  WC.panel("quick", {
    make: function (body, ui) { body.q = { view: "main", sig: "", wifi: {} }; body.classList.add("ws-quick"); },
    update: quickDraw
  });

  /* ---------- 5. Notifications and calendar ---------- */

  function noticesDraw(body, ui) {
    var st = body.n, s = ui.pc.s, sig = JSON.stringify([s.notes, s.set.dnd, s.focus, st.min]);
    if (sig === st.sig) { return; }
    st.sig = sig;
    refill(body, function () {
      var head = ui.el("div", "ws-n-head");
      head.appendChild(ui.el("h2", "", "Notifications"));
      var dnd = ui.button("ws-n-dnd", "", function () { setKey(ui, "dnd", !s.set.dnd); });
      dnd.appendChild(ui.icon(s.set.dnd ? "bell-off" : "bell"));
      dnd.setAttribute("aria-label", "Do not disturb"); dnd.title = "Do not disturb";
      dnd.setAttribute("aria-pressed", String(!!s.set.dnd));
      head.appendChild(keyed(dnd, "n:dnd"));
      if (s.notes.length) { head.appendChild(keyed(ui.button("win-btn", "Clear all", function () { ui.act("note_clear", { id: "all" }); }), "n:all")); }
      body.appendChild(head);
      if (s.set.dnd) { body.appendChild(ui.el("p", "ws-note", "Do not disturb is on. No banners will pop up.")); }
      if (!s.notes.length) { body.appendChild(ui.el("p", "ws-note", "No new notifications")); }
      s.notes.slice().reverse().forEach(function (n) {
        var card = ui.el("div", "ws-note-card"), t = ui.el("div", "ws-row-text");
        card.appendChild(ui.icon(ui.appIcon(n.app)));
        t.appendChild(ui.el("span", "ws-row-desc", ui.appName(n.app)));
        t.appendChild(ui.el("span", "ws-row-label", n.title));
        t.appendChild(ui.el("span", "", n.text));
        card.appendChild(t);
        var x = ui.button("ws-n-x", "", function () { ui.act("note_clear", { id: n.id }); });
        x.appendChild(ui.icon("close")); x.setAttribute("aria-label", "Clear notification: " + n.title); x.title = "Clear";
        card.appendChild(keyed(x, "n:" + n.id));
        body.appendChild(card);
      });
      var cal = ui.el("table", "ws-cal"), cap = ui.el("caption", "", "October 2026"), tr = ui.el("tr"), d, i;
      cal.appendChild(cap);
      ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"].forEach(function (w) { var th = ui.el("th", "", w); th.scope = "col"; tr.appendChild(th); });
      cal.appendChild(tr);
      tr = ui.el("tr");
      for (i = 0; i < 3; i++) { tr.appendChild(ui.el("td")); }
      for (d = 1; d <= 31; d++) {
        var td = ui.el("td", "", String(d));
        if (d === 12) { td.className = "is-today"; td.setAttribute("aria-current", "date"); }
        tr.appendChild(td);
        if ((d + 3) % 7 === 0 || d === 31) { cal.appendChild(tr); tr = ui.el("tr"); }
      }
      body.appendChild(cal);
      var foc = ui.el("div", "ws-n-focus");
      if (s.focus) {
        foc.appendChild(ui.el("span", "ws-row-label", "Focusing: " + s.focus.min + " minutes"));
        foc.appendChild(keyed(ui.button("win-btn win-btn--main", "Stop focus session", function () { ui.act("focus_stop"); }), "n:focus"));
      } else {
        var minus = ui.button("win-btn ws-step", "", function () { st.min = Math.max(5, st.min - 5); noticesDraw(body, ui); });
        minus.appendChild(ui.icon("minus")); minus.setAttribute("aria-label", "Fewer minutes");
        var plus = ui.button("win-btn ws-step", "", function () { st.min = Math.min(240, st.min + 5); noticesDraw(body, ui); });
        plus.appendChild(ui.icon("plus")); plus.setAttribute("aria-label", "More minutes");
        var out = ui.el("span", "ws-n-min", st.min + " mins"); out.setAttribute("role", "status");
        foc.appendChild(keyed(minus, "n:minus")); foc.appendChild(out); foc.appendChild(keyed(plus, "n:plus"));
        foc.appendChild(keyed(ui.button("win-btn win-btn--main", "Focus", function () { ui.act("focus_start", { min: st.min }); }), "n:focus"));
      }
      body.appendChild(foc);
    });
  }
  WC.panel("notices", { make: function (body) { body.n = { sig: "", min: 30 }; body.classList.add("ws-notices"); }, update: noticesDraw });

  /* ---------- 6. Effects on the practice desktop ---------- */

  function arrowSvg(size) {
    return "<svg xmlns='http://www.w3.org/2000/svg' width='" + size + "' height='" + size + "' viewBox='0 0 24 24' aria-hidden='true'><path d='M3 2v18l5-4 3 7 4-2-3-6h7z' fill='#fff' stroke='#000' stroke-width='1.5' stroke-linejoin='round'/></svg>";
  }
  var fxCount = 0;
  var ROWS = ["1234567890", "qwertyuiop", "asdfghjkl'", "zxcvbnm,.?"];

  function setup(desk, ui) {
    var fx = desk.wsFx = { n: ++fxCount, x: 50, y: 50, field: null, shift: false, ui: ui };
    function add(parent, tag, cls) { var e = DOC.createElement(tag); e.className = cls; parent.appendChild(e); return e; }
    function offButton(bar, label, key) {   // words on a wide desktop, a cross on a phone
      var b = ui.button("ws-fx-btn", "", function () { ui.act("set", { key: key, value: false }); });
      b.appendChild(ui.el("span", "ws-fx-word", label)); b.appendChild(ui.icon("close"));
      b.setAttribute("aria-label", label); b.title = label;
      bar.appendChild(b);
    }
    fx.bars = add(desk, "div", "ws-fx-bars");
    fx.cap = add(fx.bars, "div", "ws-fx-bar ws-fx-captions");
    fx.cap.appendChild(ui.icon("captions"));
    fx.capText = add(fx.cap, "p", "ws-fx-text");
    offButton(fx.cap, "Turn off captions", "captions");
    fx.nar = add(fx.bars, "div", "ws-fx-bar ws-fx-narrator");
    fx.nar.appendChild(ui.icon("narrator"));
    fx.narText = add(fx.nar, "p", "ws-fx-text");
    offButton(fx.nar, "Turn off Narrator", "narrator");
    fx.mag = add(fx.bars, "div", "ws-fx-bar ws-fx-mag");
    fx.mag.setAttribute("role", "group"); fx.mag.setAttribute("aria-label", "Magnifier");
    fx.magText = add(fx.mag, "span", "ws-fx-zoom");
    function magBtn(icon, label, fn, cls) {
      var b = ui.button("ws-fx-btn " + (cls || ""), "", fn);
      if (icon) { b.appendChild(ui.icon(icon)); } else { b.textContent = label; }
      b.setAttribute("aria-label", label); b.title = label;
      fx.mag.appendChild(b);
    }
    function zoom(d) { var s = ui.pc.s; ui.act("magnify", { to: Math.max(100, Math.min(400, s.set.zoom + d)) }); }
    function pan(dx, dy) { fx.x = Math.max(0, Math.min(100, fx.x + dx)); fx.y = Math.max(0, Math.min(100, fx.y + dy)); place(); }
    function place() { if (fx.main.style.transform) { fx.main.style.transformOrigin = fx.x + "% " + fx.y + "%"; } }
    fx.place = place;
    magBtn("minus", "Zoom out", function () { zoom(-50); });
    magBtn("plus", "Zoom in", function () { zoom(50); });
    magBtn("chevron-right", "Move left", function () { pan(-25, 0); }, "ws-turn-l");
    magBtn("chevron-up", "Move up", function () { pan(0, -25); });
    magBtn("chevron-down", "Move down", function () { pan(0, 25); });
    magBtn("chevron-right", "Move right", function () { pan(25, 0); });
    magBtn(null, "Exit Magnifier", function () { ui.act("magnify", { to: "off" }); });
    fx.main = desk.querySelector(".win-main");

    /* On-screen keyboard: types into the last text box used on the practice PC */
    fx.osk = add(desk, "div", "ws-osk");
    fx.osk.setAttribute("role", "group"); fx.osk.setAttribute("aria-label", "On-screen keyboard");
    function typing(n) {
      return !!n && (n.tagName === "TEXTAREA" || (n.tagName === "INPUT" && /^(text|search|)$/.test(n.getAttribute("type") || ""))) && !n.readOnly && !n.disabled;
    }
    function target() {
      var f = fx.field;
      if (f && f.isConnected && desk.contains(f) && f.offsetParent) { return f; }
      return desk.querySelector(".win-window.is-front textarea");
    }
    function type(ch) {
      var f = target();
      if (!f) { ui.toast("On-screen keyboard", "First tap inside a text box, such as Notepad."); return; }
      var a = f.selectionStart, b = f.selectionEnd, v = f.value;
      if (a === null || a === undefined) { a = b = v.length; }
      if (ch === null) { if (a === b) { a = Math.max(0, a - 1); } ch = ""; }
      else if (ch === "\n" && f.tagName === "INPUT") {
        f.dispatchEvent(new G.KeyboardEvent("keydown", { key: "Enter", bubbles: true, cancelable: true }));
        if (f.form) { if (f.form.requestSubmit) { f.form.requestSubmit(); } }
        return;
      }
      f.value = v.slice(0, a) + ch + v.slice(b);
      f.setSelectionRange(a + ch.length, a + ch.length);
      f.dispatchEvent(new G.Event("input", { bubbles: true }));
    }
    var shiftBtn, letters = [];
    function shiftTo(on) {
      fx.shift = on;
      shiftBtn.setAttribute("aria-pressed", String(on));
      letters.forEach(function (b) { b.textContent = on ? b.getAttribute("data-ch").toUpperCase() : b.getAttribute("data-ch"); });
    }
    function key(row, label, fn, cls, name) {
      var b = ui.button("ws-osk-key " + (cls || ""), label, fn);
      if (name) { b.setAttribute("aria-label", name); }
      row.appendChild(b);
      return b;
    }
    ROWS.forEach(function (chars) {
      var row = add(fx.osk, "div", "ws-osk-row");
      chars.split("").forEach(function (c) {
        var b = key(row, c, function () { type(fx.shift ? c.toUpperCase() : c); if (fx.shift) { shiftTo(false); } });
        b.setAttribute("data-ch", c);
        letters.push(b);
      });
    });
    var last = add(fx.osk, "div", "ws-osk-row");
    shiftBtn = key(last, "Shift", function () { shiftTo(!fx.shift); }, "ws-osk-wide");
    shiftBtn.setAttribute("aria-pressed", "false");
    key(last, "Space", function () { type(" "); }, "ws-osk-space");
    key(last, "⌫", function () { type(null); }, "ws-osk-wide", "Backspace");
    key(last, "Enter", function () { type("\n"); }, "ws-osk-wide");
    key(last, "✕", function () { ui.act("set", { key: "onscreen_keyboard", value: false }); }, "ws-osk-wide", "Close the on-screen keyboard");
    fx.osk.addEventListener("pointerdown", function (e) { e.preventDefault(); });   // the text box keeps the focus

    /* Colour filter for red-green, and layers over the whole screen */
    var holder = add(desk, "div", "ws-fx-defs");
    holder.innerHTML = "<svg width='0' height='0' aria-hidden='true'><filter id='ws-rg-" + fx.n + "' color-interpolation-filters='sRGB'><feColorMatrix type='matrix' values='1 0 0 0 0  -0.255 1.255 0 0 0  0.303 -0.545 1.242 0 0  0 0 0 1 0'/></filter></svg>";
    fx.night = add(desk, "div", "ws-fx-night");
    fx.dim = add(desk, "div", "ws-fx-dim");
    [fx.night, fx.dim, holder].forEach(function (n) { n.setAttribute("aria-hidden", "true"); });

    function nameOf(n) {
      var t = n.getAttribute("aria-label"), id = n.getAttribute("aria-labelledby"), l;
      if (!t && id) { l = DOC.getElementById(id); t = l && l.textContent; }
      if (!t && n.labels && n.labels[0]) { t = n.labels[0].textContent; }
      if (!t) { t = n.tagName === "INPUT" || n.tagName === "TEXTAREA" ? n.placeholder : n.textContent; }
      return String(t || "").replace(/\s+/g, " ").trim().slice(0, 80);
    }
    function describe(n) {
      var role = n.getAttribute("role"), tag = n.tagName, kind, state = "";
      if (role === "switch") { kind = "switch"; state = n.getAttribute("aria-checked") === "true" ? ", on" : ", off"; }
      else if (tag === "BUTTON") { kind = "button"; if (n.getAttribute("aria-pressed")) { state = n.getAttribute("aria-pressed") === "true" ? ", pressed" : ", not pressed"; } }
      else if (tag === "TEXTAREA" || (tag === "INPUT" && /^(text|search|)$/.test(n.getAttribute("type") || ""))) { kind = "edit box"; }
      else if (tag === "INPUT" && n.type === "range") { kind = "slider"; state = ", " + n.value; }
      else if (tag === "INPUT" && n.type === "checkbox") { kind = "check box"; state = n.checked ? ", ticked" : ", not ticked"; }
      else if (tag === "SELECT") { kind = "list"; state = ", " + (n.options[n.selectedIndex] || {}).text; }
      else { kind = role === "dialog" ? "window" : role === "option" ? "item" : role || ""; }
      return (nameOf(n) || "Desktop") + (kind ? ", " + kind : "") + state;
    }
    desk.addEventListener("focusin", function (e) {
      var n = e.target;
      if (fx.bars.contains(n) || fx.osk.contains(n)) { return; }
      if (typing(n)) { fx.field = n; }
      if (ui.pc.s.set.narrator) { fx.narText.textContent = "Narrator: " + describe(n); room(fx, desk); }
      if (fx.main.style.transform && fx.main.contains(n)) {   // the magnifier follows the keyboard
        var m = desk.getBoundingClientRect(), r = n.getBoundingClientRect();
        if (r.left < m.left || r.right > m.right || r.top < m.top || r.bottom > m.bottom) {
          var z = ui.pc.s.set.zoom / 100, ox = fx.x / 100 * m.width, oy = fx.y / 100 * m.height;
          var cx = (r.left + r.width / 2 - m.left - ox) / z + ox, cy = (r.top + r.height / 2 - m.top - oy) / z + oy;
          fx.x = Math.max(0, Math.min(100, (cx * z - m.width / 2) / ((z - 1) * m.width) * 100));
          fx.y = Math.max(0, Math.min(100, (cy * z - m.height / 2) / ((z - 1) * m.height) * 100));
          place();
        }
      }
    });
    desk.addEventListener("scroll", function () { desk.scrollTop = 0; desk.scrollLeft = 0; });
    if (G.MutationObserver) {
      new G.MutationObserver(function () { captions(fx, desk); }).observe(fx.main, { subtree: true, attributes: true, attributeFilter: ["data-caption"] });
    }
    return fx;
  }

  /* The bars take their own space above the desktop, so they never cover a window */
  function room(fx, desk) {
    var h = fx.bars.offsetHeight, top = h && desk.getAttribute("data-side") !== "top" ? h + 8 : 0, layer = desk.querySelector(".win-layer");
    fx.main.style.top = top ? top + "px" : "";
    if (layer) { layer.style.top = fx.main.style.top; }
    fx.bars.style.top = "";
  }

  function captions(fx, desk) {
    var s = fx.ui.pc.s, src = desk.querySelector("[data-caption]:not([data-caption=''])");
    if (!s.set.captions) { return; }
    var text = src ? src.getAttribute("data-caption") : "Live captions are on. Play something to see the words.";
    if (fx.capText.textContent !== text) { fx.capText.textContent = text; room(fx, desk); }
  }

  WC.effect(function (s, desk, ui) {
    var fx = desk.wsFx || setup(desk, ui), set = s.set, on = s.power === "on";

    var dim = Math.max(0, 60 - set.brightness) / 60 * 0.65;   // no dark layer from 60 up, and never darker than 35 percent visible
    fx.dim.style.opacity = dim;
    fx.dim.hidden = !dim || s.power === "off" || s.power === "sleep";
    fx.night.hidden = !set.night_light || s.power === "off" || s.power === "sleep";

    var scale = { 100: 1, 125: 1.12, 150: 1.25, 175: 1.36 }[set.scale] || 1;
    var z = Math.min(1.8, scale * (1 + (set.text_size - 100) / 200));
    desk.classList.toggle("ws-zoomed", z > 1);
    desk.style.setProperty("--ws-zoom", String(Math.round(z * 100) / 100));

    desk.style.filter = set.colour_filter === "grey" ? "grayscale(1)" : set.colour_filter === "redgreen" ? "url(#ws-rg-" + fx.n + ")" : "";

    var big = set.pointer_size > 1;
    desk.classList.toggle("ws-bigpointer", big);
    if (big) {
      var px = 20 + (set.pointer_size - 1) * 4;
      desk.style.setProperty("--ws-cursor", "url(\"data:image/svg+xml," + encodeURIComponent(arrowSvg(px)) + "\") " + Math.round(px / 8) + " " + Math.round(px / 12) + ", auto");
    }

    var mag = on && set.magnifier && set.zoom > 100;
    fx.main.style.transform = mag ? "scale(" + set.zoom / 100 + ")" : "";
    if (mag) { fx.place(); } else { fx.main.style.transformOrigin = ""; if (!set.magnifier) { fx.x = fx.y = 50; } }
    fx.mag.hidden = !(on && set.magnifier);
    fx.magText.textContent = set.zoom + "%";

    fx.cap.hidden = !(on && set.captions);
    captions(fx, desk);
    fx.nar.hidden = !(on && set.narrator);
    if (set.narrator && !fx.narrating) { fx.narText.textContent = "Narrator is on. Move to an item to hear about it."; }
    fx.narrating = set.narrator;

    var osk = on && set.onscreen_keyboard;
    fx.osk.hidden = !osk;
    desk.classList.toggle("ws-has-osk", osk);
    room(fx, desk);
  });
}(typeof window !== "undefined" ? window : globalThis));
