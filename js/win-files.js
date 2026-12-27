/* The Windows 11 course: the file apps of the practice PC. Nothing here touches the visitor's own files or clipboard.
   Loads after js/win-course.js (see "How to write an app" there). Every change of state goes through ui.act.

   Parts of this file:
   1. Helpers: paths, names, types, sizes
   2. Dialogs shared with other app files: WinCourse.pickFolder, Extract all, Properties, Print
   3. File Explorer: model, list, selection, commands, menus, keys, drag and drop
   4. Notepad
   5. Recycle Bin, and the extra items for desktop icons
   6. Photos (our own drawn pictures) */
(function (G) {
  "use strict";
  var WC = G.WinCourse, DOC = G.document;
  if (!WC) { return; }

  /* ---------- 1. Helpers ---------- */

  function base(p) { var a = String(p).split("/"); return a[a.length - 1]; }
  function dirOf(p) { var a = String(p).split("/"); a.pop(); return a.join("/"); }
  function join(d, n) { return d ? d + "/" + n : n; }
  function ext(p) { var n = base(p), i = n.lastIndexOf("."); return i > 0 ? n.slice(i + 1).toLowerCase() : ""; }
  function stem(n) { var i = n.lastIndexOf("."); return i > 0 ? n.slice(0, i) : n; }
  function low(p) { return String(p).toLowerCase(); }
  function under(p, d) { return low(p) === low(d) || low(p).indexOf(low(d) + "/") === 0; }
  function findKey(s, p) { var w = low(p), k; for (k in s.fs) { if (low(k) === w) { return k; } } return null; }
  function kids(s, dir) {
    var d = low(dir) + "/";
    return Object.keys(s.fs).filter(function (k) { return low(k).indexOf(d) === 0 && k.indexOf("/", d.length) < 0; });
  }
  var PLACE_ICONS = { "Home": "home", "This PC": "pc", OneDrive: "onedrive", Desktop: "desktop", Documents: "documents", Downloads: "downloads", Pictures: "pictures", Music: "music", Videos: "videos", USB: "usb" };
  function label(p) { return p === "USB" ? "USB Drive (E:)" : base(p); }
  function where(p) { return p.split("/").map(function (x, i) { return i === 0 ? label(x) : x; }).join(" > "); }
  var TYPES = { txt: "Text Document", jpg: "JPG image", jpeg: "JPG image", png: "PNG image", mp3: "MP3 audio", mp4: "MP4 video", zip: "Zipped folder", exe: "Application", pdf: "PDF document" };
  function typeName(path, node) {
    if (node.d) { return "File folder"; }
    if (node.zip) { return "Zipped folder"; }
    var e = ext(path);
    return TYPES[e] || (e ? e.toUpperCase() + " file" : "File");
  }
  function sizeText(node) { return node.d ? "" : String(node.kb || 0).replace(/\B(?=(\d{3})+(?!\d))/g, ",") + " KB"; }
  function dateText(d) { var m = /^(\d+)-(\d+)-(\d+) (.*)$/.exec(d || ""); return m ? m[3] + "/" + m[2] + "/" + m[1] + " " + m[4] : ""; }
  var OD = { online: ["cloud", "Online only"], local: ["cloud-local", "On this device"], always: ["cloud-always", "Always keep"] };
  function later(fn) { G.setTimeout(fn, 0); }
  function focusOn(n) { if (n && n.focus) { n.focus({ preventScroll: true }); } }
  function empty(n) { while (n.firstChild) { n.removeChild(n.firstChild); } }
  function winById(ui, id) { return ui.pc.s.wins.filter(function (w) { return w.id === id; })[0]; }
  function tool(ui, cls, icon, text, fn, showText) {
    var b = ui.button(cls, "", fn);
    b.appendChild(ui.icon(icon));
    if (showText) { b.appendChild(ui.el("span", "wf-lab", text)); } else { b.setAttribute("aria-label", text); }
    b.title = text;
    return b;
  }
  function off(b, is) { b.setAttribute("aria-disabled", String(!!is)); }
  function isOff(b) { return b.getAttribute("aria-disabled") === "true"; }

  /* ---------- 2. Shared dialogs ---------- */

  function allFolders(s) {
    var order = ["Desktop", "Documents", "Downloads", "Pictures", "Music", "Videos", "OneDrive", "USB"];
    return Object.keys(s.fs).filter(function (k) { return s.fs[k].d; }).sort(function (a, b) {
      var i = order.indexOf(a.split("/")[0]) - order.indexOf(b.split("/")[0]);
      return i || (low(a) < low(b) ? -1 : 1);
    });
  }
  var pickNum = 0;
  /* A list of radio buttons; returns {node, value()} */
  function radioList(ui, items, chosen, aria) {
    var box = ui.el("div", "wf-pick"), name = "wf-pick-" + (++pickNum), inputs = [];
    box.setAttribute("role", "radiogroup");
    box.setAttribute("aria-label", aria);
    items.forEach(function (it) {
      var row = ui.el("label", "wf-pick-row"), r = ui.el("input");
      r.type = "radio"; r.name = name; r.value = it.value; r.checked = it.value === chosen;
      row.style.paddingLeft = (8 + 18 * (it.depth || 0)) + "px";
      row.appendChild(r); row.appendChild(ui.icon(it.icon)); row.appendChild(ui.el("span", "", it.label));
      inputs.push(r); box.appendChild(row);
    });
    if (inputs.length && !inputs.some(function (r) { return r.checked; })) { inputs[0].checked = true; }
    later(function () { var on = box.querySelector("input:checked"); if (on && box.isConnected) { box.scrollTop = Math.max(0, on.parentNode.offsetTop - 60); } });
    return { node: box, value: function () { var h = inputs.filter(function (r) { return r.checked; })[0]; return h ? h.value : null; } };
  }
  /* opts: {title, start, name?, ok?, text?}. fn(folder, name); return false to keep the dialog open. */
  function pickFolder(ui, opts, fn) {
    var s = ui.pc.s, node = ui.el("div", "wf-form"), name = null;
    var list = radioList(ui, allFolders(s).map(function (p) {
      var depth = p.split("/").length - 1;
      return { value: p, depth: depth, label: label(p), icon: depth ? "folder" : PLACE_ICONS[p] || "folder" };
    }), findKey(s, opts.start || "") || "Documents", "Folder");
    node.appendChild(list.node);
    if (opts.name !== undefined) {
      var lab = ui.el("label", "wf-field", "File name");
      name = ui.el("input", "win-input");
      name.type = "text"; name.autocomplete = "off"; name.spellcheck = false; name.value = opts.name;
      lab.appendChild(name); node.appendChild(lab);
    }
    var d = ui.dialog({ title: opts.title, text: opts.text, node: node, buttons: [
      { label: opts.ok || (name ? "Save" : "Select folder"), main: true, fn: function () { return fn(list.value(), name ? name.value : undefined); } },
      { label: "Cancel" }] });
    if (name) { focusOn(name); var dot = name.value.lastIndexOf("."); name.setSelectionRange(0, dot > 0 ? dot : name.value.length); }
    else { focusOn(list.node.querySelector("input:checked")); }
    return d;
  }
  WC.pickFolder = pickFolder;

  function freeZipName(s, dir, name) {
    var n = name + ".zip", i = 2;
    while (findKey(s, join(dir, n))) { n = name + " (" + (i++) + ").zip"; }
    return join(dir, n);
  }
  function compress(ui, paths) {
    var to = freeZipName(ui.pc.s, dirOf(paths[0]), stem(base(paths[0])));
    return ui.act("zip", { paths: paths, to: to }).ok ? to : null;
  }
  /* show(folder) opens the new files; after() puts the focus back */
  function extractDialog(ui, path, show, after, folder) {
    var node = ui.el("div", "wf-form"), lab = ui.el("label", "wf-field", "Files will be extracted to this folder");
    var input = ui.el("input", "win-input");
    input.type = "text"; input.autocomplete = "off"; input.spellcheck = false;
    input.value = folder || join(dirOf(path), stem(base(path)));
    lab.appendChild(input); node.appendChild(lab);
    node.appendChild(ui.button("win-btn", "Browse...", function () {
      pickFolder(ui, { title: "Choose a folder", start: dirOf(path) }, function (dir) {
        later(function () { extractDialog(ui, path, show, after, join(dir, stem(base(path)))); });
      });
    }));
    var row = ui.el("label", "wf-tick"), tick = ui.el("input");
    tick.type = "checkbox"; tick.checked = true;
    row.appendChild(tick); row.appendChild(ui.el("span", "", "Show extracted files when complete"));
    node.appendChild(row);
    ui.dialog({ title: "Extract Compressed (Zipped) Folders", node: node, buttons: [
      { label: "Extract", main: true, fn: function () {
        var to = input.value.trim();
        if (!ui.act("unzip", { path: path, to: to }).ok) { return false; }
        later(function () { if (tick.checked && show) { show(findKey(ui.pc.s, to)); } if (after) { after(); } });
      } },
      { label: "Cancel" }] });
  }
  function properties(ui, path) {
    var s = ui.pc.s, n = s.fs[path];
    if (!n) { return; }
    var lines = ["Type: " + typeName(path, n), "Location: " + (dirOf(path) ? where(dirOf(path)) : "This PC")];
    if (n.d) {
      var inside = Object.keys(s.fs).filter(function (k) { return k !== path && under(k, path); });
      lines.push("Contains: " + inside.filter(function (k) { return !s.fs[k].d; }).length + " files, " + inside.filter(function (k) { return s.fs[k].d; }).length + " folders");
    } else { lines.push("Size: " + sizeText(n)); }
    lines.push("Modified: " + dateText(n.date));
    if (n.od) { lines.push("OneDrive: " + OD[n.od][1]); }
    ui.dialog({ title: base(path) + " Properties", text: lines.join("\n") });
  }
  /* Uses the print dialog of js/win-apps.js when it has one (WinCourse.printDialog); else this small one. */
  function print(ui, file) {
    if (WC.printDialog) { WC.printDialog(ui, file); return; }
    var printers = ui.pc.s.dev.printers;
    if (!printers.length) { ui.dialog({ title: "Print", text: "Add a printer first, in Settings, Bluetooth & devices." }); return; }
    var node = ui.el("div", "wf-form");
    function field(text, control) { var l = ui.el("label", "wf-field", text); l.appendChild(control); node.appendChild(l); return control; }
    function select(list, on) {
      var sel = ui.el("select", "win-input");
      list.forEach(function (v) { var o = ui.el("option", "", v[1]); o.value = v[0]; o.selected = v[0] === on; sel.appendChild(o); });
      return sel;
    }
    var def = printers.filter(function (p) { return p.def; })[0] || printers[0];
    var who = field("Printer", select(printers.map(function (p) { return [p.name, p.name]; }), def.name));
    var copies = field("Copies", ui.el("input", "win-input"));
    copies.type = "number"; copies.min = 1; copies.max = 99; copies.value = 1;
    var way = field("Orientation", select([["portrait", "Portrait"], ["landscape", "Landscape"]], "portrait"));
    ui.dialog({ title: "Print " + base(file), node: node, buttons: [
      { label: "Print", main: true, fn: function () {
        if (!ui.act("print", { file: file, copies: Number(copies.value), orient: way.value, printer: who.value }).ok) { return false; }
        ui.toast("Printing", base(file) + " was sent to " + who.value + ".");
      } },
      { label: "Cancel" }] });
  }

  /* ---------- 3. File Explorer ---------- */

  var QUICK = ["Desktop", "Downloads", "Documents", "Pictures", "Music", "Videos"];
  var VIEWS = [["xl", "Extra large icons"], ["large", "Large icons"], ["medium", "Medium icons"], ["small", "Small icons"], ["list", "List"], ["details", "Details"], ["tiles", "Tiles"]];
  var SORTS = [["name", "Name"], ["date", "Date modified"], ["type", "Type"], ["size", "Size"]];

  function exPath(w) { return w.data.tabs[w.data.tab]; }

  /* The folder on screen: {path, zip, search, items:[{key, path, name, node, icon, group, place}]} */
  function model(ui, body, w) {
    var s = ui.pc.s, path = exPath(w), term = (w.data.search || "").trim(), m = { path: path, search: term, zip: false, items: [], sections: false };
    var node = s.fs[path];
    function item(p, extra) {
      var n = s.fs[p], o = { key: p, path: p, node: n, name: p.indexOf("/") < 0 ? label(p) : ui.fileName(p), icon: ui.fileIcon(p) }, k;
      for (k in extra) { o[k] = extra[k]; }
      return o;
    }
    if (term) {
      var inside = path === "Home" || path === "This PC" ? null : path;
      m.items = Object.keys(s.fs).filter(function (k) {
        return k.indexOf("/") > 0 && (!inside || under(k, inside)) && k !== inside && low(base(k)).indexOf(low(term)) >= 0;
      }).map(function (k) { return item(k, { place: where(dirOf(k)) }); });
    } else if (path === "Home") {
      m.sections = true;
      m.items = QUICK.filter(function (p) { return s.fs[p]; }).map(function (p) { return item(p, { key: "quick:" + p, group: "Quick access", place: "This PC" }); })
        .concat(Object.keys(s.fs).filter(function (k) { return !s.fs[k].d; })
          .sort(function (a, b) { return String(s.fs[b].date).localeCompare(String(s.fs[a].date)); }).slice(0, 8)
          .map(function (k) { return item(k, { group: "Recent", place: where(dirOf(k)) }); }));
      return m;
    } else if (path === "This PC") {
      m.sections = true;
      m.items = QUICK.filter(function (p) { return s.fs[p]; }).map(function (p) { return item(p, { group: "Folders" }); });
      m.items.push({ key: "drive:C", path: null, name: "Local Disk (C:)", icon: "drive", group: "Devices and drives", node: { d: true, date: "" }, place: s.store.free + " GB free of " + s.store.total + " GB" });
      if (s.dev.usb) { m.items.push(item("USB", { group: "Devices and drives", icon: "usb" })); }
      return m;
    } else if (node && node.zip) {
      m.zip = true;
      var dir = body.zipDir || "", seen = {};
      Object.keys(node.zip).forEach(function (n) {
        if (dir && n.indexOf(dir + "/") !== 0) { return; }
        var rest = n.slice(dir ? dir.length + 1 : 0), first = rest.split("/")[0], full = join(dir, first);
        if (!first || seen[full]) { return; }
        seen[full] = true;
        var inner = node.zip[full] || { d: true };
        m.items.push({ key: "zip:" + full, path: null, inZip: full, node: inner, name: inner.d || s.set.file_ext ? first : stem(first), real: first,
          icon: inner.d ? "folder" : ext(first) === "txt" ? "file-text" : "file-other" });
      });
    } else if (node) {
      m.items = kids(s, path).map(function (k) { return item(k); });
    }
    /* sort, folders first when the order is A to Z, then group */
    var by = w.data.sort, turn = w.data.desc ? -1 : 1;
    function val(x) { return by === "date" ? String(x.node.date) : by === "size" ? x.node.kb || 0 : by === "type" ? typeName(x.real || x.key, x.node) : low(x.name); }
    m.items.sort(function (a, b) {
      if (!!a.node.d !== !!b.node.d) { return (a.node.d ? -1 : 1) * turn; }
      var x = val(a), y = val(b);
      if (x === y) { x = low(a.name); y = low(b.name); }
      return (x < y ? -1 : x > y ? 1 : 0) * turn;
    });
    var group = w.data.group;
    if (group && group !== "none") {
      m.sections = true;
      m.items.forEach(function (x) {
        if (group === "name") { x.group = x.name.charAt(0).toUpperCase(); }
        else if (group === "type") { x.group = typeName(x.real || x.key, x.node); }
        else if (group === "date") { var d = String(x.node.date).slice(0, 10); x.group = d >= "2026-10-12" ? "Today" : d >= "2026-10-05" ? "Last week" : d >= "2026-10-01" ? "Earlier this month" : d >= "2026-01-01" ? "Earlier this year" : "A long time ago"; }
        else { x.group = x.node.d ? "Folders" : x.node.kb < 100 ? "Small (under 100 KB)" : x.node.kb < 10000 ? "Medium (100 KB to 10 MB)" : "Large (over 10 MB)"; }
      });
      var order = [];
      m.items.forEach(function (x) { if (order.indexOf(x.group) < 0) { order.push(x.group); } });
      m.items.sort(function (a, b) { return order.indexOf(a.group) - order.indexOf(b.group); });
    }
    return m;
  }

  function makeExplorer(win, body, ui) {
    var id = win.id, el = ui.el;
    body.sel = []; body.anchor = null; body.cur = null; body.zipDir = ""; body.hist = []; body.details = false;
    var root = el("div", "wf-ex");
    body.appendChild(root);

    function w() { return winById(ui, id); }
    /* The file actions work on the front Explorer window: make this one front first */
    function mine() {
      var s = ui.pc.s, list = s.wins.filter(function (x) { return x.app === "explorer" && x.desk === s.desk; });
      if (list.length && list[list.length - 1].id !== id) { ui.act("front", { id: id, app: "explorer" }); }
    }
    function run(name, args) { mine(); return ui.act(name, args); }
    function refresh() { var x = w(); if (x) { update(x); } }

    /* ---- the fixed parts ---- */
    var tabs = el("div", "wf-tabs");
    tabs.setAttribute("role", "toolbar"); tabs.setAttribute("aria-label", "Tabs");
    var addr = el("div", "wf-addr");
    var navBtn = tool(ui, "wf-tool wf-navbtn", "list", "Show the navigation pane", function () { setDrawer(!root.classList.contains("is-navopen")); });
    var back = tool(ui, "wf-tool", "back", "Back", function () { history(-1); });
    var fwd = tool(ui, "wf-tool", "forward", "Forward", function () { history(1); });
    var up = tool(ui, "wf-tool", "up", "Up", goUp);
    var ref = tool(ui, "wf-tool", "refresh", "Refresh", function () { body.sig = ""; refresh(); ui.announce("Refreshed"); });
    var crumbs = el("nav", "wf-crumbs");
    crumbs.setAttribute("aria-label", "Address bar");
    var form = el("form", "wf-search");
    var search = el("input", "win-input");
    search.type = "search"; search.autocomplete = "off";
    form.appendChild(search);
    [navBtn, back, fwd, up, ref, crumbs, form].forEach(function (n) { addr.appendChild(n); });
    var searchTimer = null;
    function doSearch() {
      G.clearTimeout(searchTimer);
      var x = w(), t = search.value.trim();
      if (!x) { return; }
      body.typed = search.value;
      if (t && t !== (x.data.search || "")) { run("search", { text: t, where: "files" }); }
      else if (!t && x.data.search) { run("go", { path: exPath(x) }); }
    }
    search.addEventListener("input", function () { G.clearTimeout(searchTimer); searchTimer = G.setTimeout(doSearch, 700); });
    search.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && search.value) { e.preventDefault(); e.stopPropagation(); search.value = ""; doSearch(); }
    });
    form.addEventListener("submit", function (e) { e.preventDefault(); doSearch(); });

    var cmd = el("div", "wf-cmd");
    cmd.setAttribute("role", "toolbar"); cmd.setAttribute("aria-label", "File commands");
    function command(icon, text, fn, showText) {
      var b = tool(ui, "wf-tool" + (showText ? " wf-tool--text" : ""), icon, text, function () { if (!isOff(b)) { fn(b); } }, showText);
      cmd.appendChild(b);
      return b;
    }
    var bNew = command("plus", "New", function (b) { ui.menu(newItems(), b); }, true);
    var bCut = command("cut", "Cut", function () { run("file_cut", { paths: chosen() }); });
    var bCopy = command("copy", "Copy", function () { run("file_copy", { paths: chosen() }); });
    var bPaste = command("paste", "Paste", function () { paste(); });
    var bRename = command("rename", "Rename", function () { startRename(chosen()[0]); });
    var bShare = command("share", "Share", share);
    var bDelete = command("delete", "Delete", function () { del(false); });
    cmd.appendChild(el("span", "wf-gap"));
    command("sort", "Sort", function (b) { ui.menu(sortItems().concat([{ sep: true }, { label: "Group by", icon: "group", items: groupItems() }]), b); }, true);
    command("view", "View", function (b) { ui.menu(viewItems(), b); }, true);
    var bExtract = command("extract", "Extract all", function () { extract(body.zipTarget); }, true);
    command("more", "See more", function (b) { ui.menu(moreItems(), b); });
    var bDetails = command("details", "Details", function () { body.details = !body.details; refresh(); }, true);

    var mid = el("div", "wf-mid");
    var nav = el("nav", "wf-nav");
    nav.setAttribute("aria-label", "Navigation pane");
    var shade = ui.button("wf-shade", "", function () { setDrawer(false); });
    shade.setAttribute("aria-label", "Close the navigation pane");
    var main = el("div", "wf-main");
    var head = el("div", "wf-head");
    var list = el("div", "wf-list");
    list.setAttribute("role", "listbox");
    list.setAttribute("aria-multiselectable", "true");
    var none = el("p", "wf-none");
    var plug = tool(ui, "win-btn wf-plug", "usb", "Plug in the USB stick", function () { run("usb_in", {}); refocus(); }, true);
    plug.hidden = true;
    main.appendChild(head); main.appendChild(list); main.appendChild(none); main.appendChild(plug);
    var pane = el("aside", "wf-pane");
    pane.setAttribute("aria-label", "Details pane");
    mid.appendChild(nav); mid.appendChild(shade); mid.appendChild(main); mid.appendChild(pane);
    var status = el("div", "wf-status");
    [tabs, addr, cmd, mid, status].forEach(function (n) { root.appendChild(n); });

    function setDrawer(open) {
      root.classList.toggle("is-navopen", open);
      navBtn.setAttribute("aria-expanded", String(open));
      if (open) { focusOn(nav.querySelector("button")); }
    }
    navBtn.setAttribute("aria-expanded", "false");

    /* ---- moving around ---- */
    function hist() { var i = w().data.tab; return body.hist[i] || (body.hist[i] = { back: [], fwd: [], last: null }); }
    function go(path) { setDrawer(false); body.zipDir = ""; return run("go", { path: path }); }
    function history(step) {
      var h = hist(), from = step < 0 ? h.back : h.fwd, to = step < 0 ? h.fwd : h.back;
      if (!from.length) { return; }
      var target = from.pop(), here = h.last;
      h.last = target;
      to.push(here);
      if (!go(target).ok) { to.pop(); h.last = here; refresh(); }
    }
    function parent(x) {
      var p = exPath(x);
      if (p === "Home" || p === "This PC") { return null; }
      return dirOf(p) || "This PC";
    }
    function goUp() {
      var x = w();
      if (body.zipDir) { body.zipDir = dirOf(body.zipDir); refresh(); return; }
      var p = parent(x);
      if (p) { go(p); }
    }
    function newTab(path) { run("tab_new", { path: path || "Home" }); }
    function closeTab(n) {
      var x = w();
      if (!x) { return; }
      body.hist.splice(n, 1);
      run("tab_close", { n: n });
    }

    /* ---- selection ---- */
    function nodes() { return Array.prototype.slice.call(list.querySelectorAll(".wf-item")); }
    function itemOf(key) { return body.m.items.filter(function (i) { return i.key === key; })[0]; }
    function chosenItems() { return body.m.items.filter(function (i) { return body.sel.indexOf(i.key) >= 0; }); }
    function chosen() { return chosenItems().filter(function (i) { return i.path; }).map(function (i) { return i.path; }); }
    function select(keys, cur) {
      body.sel = keys;
      if (cur) { body.cur = cur; }
      paint();
    }
    function toggle(key) {
      var i = body.sel.indexOf(key), next = body.sel.slice();
      if (i >= 0) { next.splice(i, 1); } else { next.push(key); }
      body.anchor = key;
      select(next, key);
    }
    function range(key) {
      var keys = nodes().map(function (n) { return n.getAttribute("data-key"); }), a = keys.indexOf(body.anchor), b = keys.indexOf(key);
      if (a < 0) { a = b; body.anchor = key; }
      select(keys.slice(Math.min(a, b), Math.max(a, b) + 1), key);
    }
    function only(key) { body.anchor = key; select([key], key); }
    function focusKey(key) {
      var home = body.closest(".win-window");
      if (home && !home.classList.contains("is-front")) { return; }   // never pull a window from behind
      var n = nodes().filter(function (x) { return x.getAttribute("data-key") === key; })[0] || list.querySelector(".wf-item[tabindex='0']");
      focusOn(n || list);
    }
    function refocus() { later(function () { if (body.isConnected && !body.renaming && !ui.root.querySelector(".win-modal")) { focusKey(body.cur); } }); }

    /* Paint the selection, the command bar, the status bar and the details pane */
    function paint() {
      var m = body.m, x = w();
      if (!m || !x) { return; }
      var all = nodes(), tabbed = false;
      all.forEach(function (n) {
        var key = n.getAttribute("data-key"), on = body.sel.indexOf(key) >= 0;
        n.setAttribute("aria-selected", String(on));
        n.tabIndex = -1;
        if (key === body.cur) { n.tabIndex = 0; tabbed = true; }
      });
      if (!tabbed && all[0]) { all[0].tabIndex = 0; }
      list.tabIndex = all.length ? -1 : 0;
      var picks = chosenItems(), files = chosen(), real = !m.zip && !m.search && m.path !== "Home" && m.path !== "This PC";
      var clip = ui.pc.s.clip.now;
      off(bNew, !real); off(bCut, !files.length); off(bCopy, !files.length);
      off(bPaste, !real || !(clip && clip.files)); off(bRename, files.length !== 1 || files[0].indexOf("/") < 0);
      off(bShare, !files.length || files.some(function (p) { return ui.pc.s.fs[p].d; })); off(bDelete, !files.length);
      body.zipTarget = m.zip ? m.path : files.length === 1 && ui.pc.s.fs[files[0]].zip ? files[0] : null;
      bExtract.hidden = !body.zipTarget;
      bDetails.setAttribute("aria-pressed", String(body.details));
      status.textContent = "";
      status.appendChild(el("span", "", m.items.length + (m.items.length === 1 ? " item" : " items")));
      if (picks.length) {
        var kb = picks.every(function (i) { return !i.node.d; }) ? picks.reduce(function (t, i) { return t + (i.node.kb || 0); }, 0) : null;
        status.appendChild(el("span", "", picks.length + (picks.length === 1 ? " item" : " items") + " selected" + (kb !== null ? "  " + sizeText({ kb: kb }) : "")));
      }
      pane.hidden = !body.details;
      if (body.details) { fillPane(picks); }
    }
    function fillPane(picks) {
      empty(pane);
      var close = tool(ui, "wf-tool wf-pane-close", "close", "Close the details pane", function () { body.details = false; paint(); focusOn(bDetails); });
      pane.appendChild(close);
      var one = picks.length === 1 ? picks[0] : null;
      if (!one) {
        pane.appendChild(el("p", "wf-pane-name", picks.length ? picks.length + " items selected" : label(body.m.path)));
        pane.appendChild(el("p", "wf-muted", picks.length ? "" : "Select one item to see its details."));
        return;
      }
      var pic = el("div", "wf-pane-pic");
      if (one.path && !one.node.d && /^(jpe?g|png)$/.test(ext(one.path))) { pic.innerHTML = picture(one.path, ui.pc.s).svg; }
      else if (one.node.t !== undefined) { pic.appendChild(el("pre", "wf-pane-text", one.node.t.slice(0, 300) || "(empty)")); }
      else { pic.appendChild(ui.icon(one.icon)); }
      pane.appendChild(pic);
      pane.appendChild(el("p", "wf-pane-name", one.name));
      var dl = el("dl", "wf-facts");
      function fact(a, b) { if (b) { dl.appendChild(el("dt", "", a)); dl.appendChild(el("dd", "", b)); } }
      fact("Type", one.key === "drive:C" ? "Local disk" : typeName(one.real || one.path || "", one.node));
      fact("Size", sizeText(one.node));
      fact("Modified", dateText(one.node.date));
      fact("Location", one.path && dirOf(one.path) ? where(dirOf(one.path)) : one.place);
      fact("Status", one.node.od ? OD[one.node.od][1] : "");
      pane.appendChild(dl);
    }

    /* ---- commands ---- */
    function open(key) {
      var i = itemOf(key);
      if (!i) { return; }
      if (i.inZip !== undefined) {
        if (i.node.d) { body.zipDir = i.inZip; body.sel = []; refresh(); refocus(); return; }
        ui.dialog({ title: i.real, text: (i.node.t !== undefined ? i.node.t + "\n\n" : "") + "This file is inside a zip. Choose Extract all to use it." });
        return;
      }
      if (!i.path) { return; }
      var n = ui.pc.s.fs[i.path];
      if (n.d || n.zip) { if (go(i.path).ok) { refocus(); } } else { ui.openFile(i.path); }
    }
    function freeName(dir, name, tail) {
      var n = name + tail, i = 2;
      while (findKey(ui.pc.s, join(dir, n))) { n = name + " (" + (i++) + ")" + tail; }
      return join(dir, n);
    }
    function newItem(folder) {
      var x = w(), dir = exPath(x);
      if (!body.m || body.m.zip || body.m.search || dir === "Home" || dir === "This PC") { ui.toast("New", "Open a folder first."); return; }
      var path = folder ? freeName(dir, "New folder", "") : freeName(dir, "New Text Document", ".txt");
      if (run(folder ? "mkdir" : "new_file", { path: path }).ok) { only(path); startRename(path); }
    }
    function paste(to) {
      var x = w();
      if (run("file_paste", { to: to || exPath(x) }).ok) { refocus(); }
    }
    function del(forever) {
      var paths = chosen();
      if (!paths.length) { return; }
      var usb = paths.every(function (p) { return under(p, "USB"); });
      var what = paths.length === 1 ? "\"" + base(paths[0]) + "\"" : "these " + paths.length + " items";
      function act(name) { if (run(name, { paths: paths }).ok) { ui.announce("Deleted"); } }
      if (!forever && !usb) { act("delete"); refocus(); return; }
      ui.dialog({ title: "Delete for good?", text: "Delete " + what + " for good? It will not go to the Recycle Bin. You cannot get it back.",
        buttons: [{ label: "Yes", fn: function () { act(forever ? "delete_forever" : "delete"); refocus(); } }, { label: "No", main: true }] });
    }
    function share() {
      ui.dialog({ title: "Share", text: "This practice PC cannot send files. On a real PC, Share sends a file to a person or an app." });
    }
    function moveTo(copy) {
      var paths = chosen();
      if (!paths.length) { return; }
      pickFolder(ui, { title: copy ? "Copy to..." : "Move to...", start: dirOf(paths[0]), ok: copy ? "Copy here" : "Move here" }, function (dir) {
        if (!run(copy ? "copy" : "move", { paths: paths, to: dir }).ok) { return false; }
        ui.toast(copy ? "Copied" : "Moved", "Now in " + where(dir) + ".");
        refocus();
      });
    }
    function zip() {
      var made = compress(ui, chosen());
      if (made) { var x = w(); if (x && low(dirOf(made)) === low(exPath(x))) { only(made); startRename(made); } }
    }
    function extract(path) {
      extractDialog(ui, path, function (folder) { if (folder) { go(folder); } }, refocus);
    }
    function eject() {
      if (ui.act("usb_eject").ok) { ui.toast("Safe to remove", "You can now take out the USB stick."); }
    }

    /* ---- menus ---- */
    function newItems() {
      return [{ label: "Folder", icon: "new-folder", key: "Ctrl+Shift+N", fn: function () { newItem(true); } },
        { label: "Text Document", icon: "file-text", fn: function () { newItem(false); } }];
    }
    function viewItems() {
      var x = w();
      return VIEWS.map(function (v) { return { label: v[1], checked: x.data.view === v[0], fn: function () { run("view", { mode: v[0] }); refocus(); } }; });
    }
    function sortItems() {
      var x = w();
      function opt(label2, checked, by, desc) { return { label: label2, checked: checked, fn: function () { run("sort", { by: by, desc: desc }); refocus(); } }; }
      return SORTS.map(function (v) { return opt(v[1], x.data.sort === v[0], v[0], x.data.desc); })
        .concat([{ sep: true }, opt("Ascending", !x.data.desc, x.data.sort, false), opt("Descending", !!x.data.desc, x.data.sort, true)]);
    }
    function groupItems() {
      var x = w();
      return [["none", "(None)"]].concat(SORTS).map(function (v) {
        return { label: v[1], checked: (x.data.group || "none") === v[0], fn: function () { run("group", { by: v[0] }); refocus(); } };
      });
    }
    function undoItem() {
      return { label: "Undo", icon: "undo", key: "Ctrl+Z", off: !ui.pc.s.fundo.length, fn: function () { if (run("file_undo").ok) { refocus(); } } };
    }
    function moreItems() {
      var files = chosen(), x = w();
      return [undoItem(),
        { label: "Select all", icon: "check", key: "Ctrl+A", fn: selectAll },
        { sep: true },
        body.zipTarget ? { label: "Extract all...", icon: "extract", fn: function () { extract(body.zipTarget); } } : null,
        { label: "Move to... (for touch)", icon: "forward", off: !files.length, fn: function () { moveTo(false); } },
        { label: "Copy to... (for touch)", icon: "copy", off: !files.length, fn: function () { moveTo(true); } },
        { label: "Compress to ZIP file", icon: "file-zip", off: !files.length, fn: zip },
        { label: "Properties", icon: "info", off: files.length !== 1 && !ui.pc.s.fs[exPath(x)], fn: function () { properties(ui, files.length === 1 ? files[0] : exPath(w())); } }];
    }
    function itemMenu(key, at) {
      var i = itemOf(key);
      if (!i) { return; }
      if (body.sel.indexOf(key) < 0) { only(key); } else { body.cur = key; }
      focusKey(key);
      if (i.inZip !== undefined) {
        ui.menu([{ label: "Open", icon: "open", fn: function () { open(key); } }, { label: "Extract all...", icon: "extract", fn: function () { extract(exPath(w())); } }], at);
        return;
      }
      if (!i.path) { return; }
      var files = chosen(), n = ui.pc.s.fs[i.path], one = files.length === 1, rootF = i.path.indexOf("/") < 0;
      var items = [{ label: "Open", icon: "open", key: "Enter", fn: function () { open(key); } }];
      if (n.d && one) { items.push({ label: "Open in new tab", icon: "plus", fn: function () { newTab(i.path); } }); }
      if (i.path === "USB") { items.push({ label: "Eject", icon: "eject", fn: eject }, { label: "Properties", icon: "info", fn: function () { properties(ui, i.path); } }); ui.menu(items, at); return; }
      items.push({ sep: true },
        { label: "Cut", icon: "cut", key: "Ctrl+X", off: rootF, fn: function () { run("file_cut", { paths: files }); } },
        { label: "Copy", icon: "copy", key: "Ctrl+C", fn: function () { run("file_copy", { paths: files }); } });
      if (n.d && one) { items.push({ label: "Paste", icon: "paste", off: !(ui.pc.s.clip.now && ui.pc.s.clip.now.files), fn: function () { paste(i.path); } }); }
      items.push({ label: "Rename", icon: "rename", key: "F2", off: !one || rootF, fn: function () { startRename(i.path); } },
        { label: "Share", icon: "share", off: !!n.d, fn: share },
        { label: "Delete", icon: "delete", key: "Delete", off: rootF, fn: function () { del(false); } },
        { sep: true },
        { label: "Move to... (for touch)", icon: "forward", off: rootF, fn: function () { moveTo(false); } },
        { label: "Copy to... (for touch)", icon: "copy", fn: function () { moveTo(true); } },
        { label: "Compress to ZIP file", icon: "file-zip", off: rootF, fn: zip });
      if (n.zip && one) { items.push({ label: "Extract all...", icon: "extract", fn: function () { extract(i.path); } }); }
      if (n.od) {
        items.push({ sep: true },
          { label: "Always keep on this device", icon: "cloud-always", checked: n.od === "always", fn: function () { keep(files, n.od === "always" ? "local" : "always"); } },
          { label: "Free up space", icon: "cloud", off: n.od === "online", fn: function () { keep(files, "online"); } });
      }
      items.push({ label: "Properties", icon: "info", off: !one, fn: function () { properties(ui, i.path); } },
        { sep: true }, { label: "Customize menu", icon: "settings", off: true });
      ui.menu(items, at);
    }
    function keep(paths, how) { paths.forEach(function (p) { if (ui.pc.s.fs[p] && ui.pc.s.fs[p].od) { run("keep", { path: p, how: how }); } }); refocus(); }
    function spaceMenu(at) {
      var m = body.m, real = !m.zip && !m.search && m.path !== "Home" && m.path !== "This PC", clip = ui.pc.s.clip.now;
      select([]);
      ui.menu([
        { label: "View", icon: "view", items: viewItems() },
        { label: "Sort by", icon: "sort", items: sortItems() },
        { label: "Group by", icon: "group", items: groupItems() },
        { label: "Refresh", icon: "refresh", fn: function () { body.sig = ""; refresh(); } },
        { sep: true },
        { label: "Paste", icon: "paste", key: "Ctrl+V", off: !real || !(clip && clip.files), fn: function () { paste(); } },
        undoItem(),
        { label: "New", icon: "plus", off: !real, items: newItems() },
        m.zip ? { label: "Extract all...", icon: "extract", fn: function () { extract(m.path); } } : null,
        { sep: true },
        { label: "Properties", icon: "info", off: !ui.pc.s.fs[m.path], fn: function () { properties(ui, m.path); } },
        { label: "Customize menu", icon: "settings", off: true }
      ], at);
    }
    ui.onMenu(main, function (at, e) { if (!e.target.closest(".wf-item, .wf-head")) { spaceMenu(at); } });
    main.addEventListener("click", function (e) { if (!e.target.closest(".wf-item, .wf-head") && !body.dragged) { select([]); } });

    /* ---- rename in place ---- */
    function startRename(path) {
      if (!path || path.indexOf("/") < 0) { return; }
      var node = nodes().filter(function (n) { return n.getAttribute("data-key") === path; })[0];
      if (!node) { return; }
      var span = node.querySelector(".wf-name"), was = span.textContent, done = false;
      var input = el("input", "win-input wf-rename");
      input.type = "text"; input.value = was; input.autocomplete = "off"; input.spellcheck = false;
      input.setAttribute("aria-label", "New name for " + was);
      body.renaming = input;
      span.textContent = "";
      span.appendChild(input);
      node.scrollIntoView({ block: "nearest" });
      focusOn(input);
      var dot = was.lastIndexOf(".");
      input.setSelectionRange(0, dot > 0 && !ui.pc.s.fs[path].d ? dot : was.length);
      function finish(save, back2) {
        if (done) { return; }
        done = true; body.renaming = null;
        var to = input.value.trim(), ok = false;
        body.sig = "";
        if (save && to && to !== was && ui.pc.s.fs[path]) {
          ok = run("rename", { path: path, to: to }).ok;
          if (ok) {
            var want = low(join(dirOf(path), to));
            var hit = kids(ui.pc.s, dirOf(path)).filter(function (k) { return low(k) === want || low(k).indexOf(want + ".") === 0; })[0];
            if (hit) { body.sel = [hit]; body.cur = hit; body.anchor = hit; }
          }
        }
        refresh();
        if (back2) { focusKey(body.cur); }
      }
      input.addEventListener("keydown", function (e) {
        e.stopPropagation();
        if (e.key === "Enter") { e.preventDefault(); finish(true, true); }
        else if (e.key === "Escape") { e.preventDefault(); finish(false, true); }
      });
      input.addEventListener("blur", function () { finish(true, false); });
      ["click", "dblclick", "pointerdown", "contextmenu"].forEach(function (t) { input.addEventListener(t, function (e) { e.stopPropagation(); }); });
    }

    /* ---- drag and drop (mouse and pen; on touch use Move to...) ---- */
    function dropAt(x, y, paths) {
      var t = DOC.elementFromPoint(x, y), hit, path = null, node = null;
      if (!t || !ui.root.contains(t)) { return null; }
      if ((hit = t.closest("[data-drop]"))) { path = hit.getAttribute("data-drop"); node = hit; }
      else if ((hit = t.closest(".win-icon")) && ui.pc.s.fs[hit.getAttribute("data-id")]) { path = hit.getAttribute("data-id"); node = hit; }
      else if ((hit = t.closest(".win-icons, .win-area > .win-wins"))) { path = "Desktop"; node = hit; }
      else if ((hit = t.closest(".wf-main")) && ui.root.contains(hit)) { path = hit.getAttribute("data-here"); node = hit; }
      if (!path || !ui.pc.s.fs[path] || !ui.pc.s.fs[path].d) { return null; }
      if (paths.some(function (p) { return under(path, p) || low(dirOf(p)) === low(path); })) { return null; }
      return { path: path, node: node };
    }
    function dragStart(e, key) {
      if (e.pointerType === "touch" || e.button !== 0 || e.target.closest("input, .wf-check")) { return; }
      var sx = e.clientX, sy = e.clientY, ghost = null, paths = null, over = null, pid = e.pointerId;
      function mark(t) {
        if (over && over.node) { over.node.classList.remove("wf-drop"); }
        over = t;
        if (t) { t.node.classList.add("wf-drop"); }
      }
      function copying(ev, to) { return ev.ctrlKey || ev.metaKey || paths.some(function (p) { return under(p, "USB") !== under(to, "USB"); }); }
      function move(ev) {
        if (ev.pointerId !== pid) { return; }
        if (!ghost) {
          if (Math.abs(ev.clientX - sx) + Math.abs(ev.clientY - sy) < 7) { return; }
          if (body.sel.indexOf(key) < 0) { only(key); }
          paths = chosen().filter(function (p) { return p.indexOf("/") > 0; });
          if (!paths.length) { stop(); return; }
          ghost = el("div", "wf-ghost");
          ui.root.appendChild(ghost);
          body.dragged = true;
        }
        ev.preventDefault();
        [nav, main].forEach(function (box) {   // near the top or bottom of a list: scroll it
          var r = box.getBoundingClientRect();
          if (ev.clientX < r.left || ev.clientX > r.right) { return; }
          if (ev.clientY > r.bottom - 20) { box.scrollTop += 10; } else if (ev.clientY < r.top + 20) { box.scrollTop -= 10; }
        });
        var t = dropAt(ev.clientX, ev.clientY, paths);
        mark(t);
        ghost.textContent = (paths.length === 1 ? base(paths[0]) : paths.length + " items") + (t ? " : " + (copying(ev, t.path) ? "Copy to " : "Move to ") + label(t.path) : "");
        var d = ui.root.getBoundingClientRect();
        ghost.style.left = Math.max(0, Math.min(d.width - ghost.offsetWidth, ev.clientX - d.left + 12)) + "px";
        ghost.style.top = (ev.clientY - d.top + 14) + "px";
      }
      function end(ev) {
        if (ev.pointerId !== pid) { return; }
        var t = over, used = !!ghost;
        var name = t && used && ev.type === "pointerup" ? (copying(ev, t.path) ? "copy" : "move") : null;
        stop();
        if (name) { run(name, { paths: paths, to: t.path }); }
        if (used) { later(function () { body.dragged = false; }); }
      }
      function stop() {
        mark(null);
        if (ghost) { ui.root.removeChild(ghost); ghost = null; }
        G.removeEventListener("pointermove", move);
        G.removeEventListener("pointerup", end);
        G.removeEventListener("pointercancel", end);
      }
      G.addEventListener("pointermove", move);
      G.addEventListener("pointerup", end);
      G.addEventListener("pointercancel", end);
    }

    /* ---- one item ---- */
    function itemNode(i, view, m) {
      var n = el("div", "wf-item");
      n.setAttribute("role", "option");
      n.setAttribute("data-key", i.key);
      if (i.path && i.node.d && !m.zip) { n.setAttribute("data-drop", i.path); }
      var clip = ui.pc.s.clip.now;
      if (clip && clip.cut && clip.files && clip.files.indexOf(i.path) >= 0) { n.classList.add("is-cut"); }
      var check = el("span", "wf-check");
      check.setAttribute("aria-hidden", "true");
      check.appendChild(ui.icon("check"));
      n.appendChild(check);
      n.appendChild(ui.icon(i.icon));
      var text = el("span", "wf-text");
      text.appendChild(el("span", "wf-name", i.name));
      var kind = i.key === "drive:C" ? "Local disk" : typeName(i.real || i.path || "", i.node), od = i.node.od ? OD[i.node.od] : null;
      if (view === "details") {
        if (i.place) { text.appendChild(el("span", "wf-sub", i.place)); }
        n.appendChild(text);
        var st = el("span", "wf-col wf-col-od");
        if (od) { st.appendChild(ui.icon(od[0])); st.title = od[1]; }
        n.appendChild(st);
        n.appendChild(el("span", "wf-col wf-col-date", dateText(i.node.date)));
        n.appendChild(el("span", "wf-col wf-col-type", kind));
        n.appendChild(el("span", "wf-col wf-col-size", sizeText(i.node)));
      } else {
        if (view === "tiles") { text.appendChild(el("span", "wf-sub", kind)); text.appendChild(el("span", "wf-sub", sizeText(i.node))); }
        if (i.place) { text.appendChild(el("span", "wf-sub", i.place)); }
        n.appendChild(text);
        if (od) { var mark = ui.icon(od[0]); mark.classList.add("wf-od"); mark.title = od[1]; n.appendChild(mark); }
      }
      n.setAttribute("aria-label", [i.name, kind, i.place, dateText(i.node.date), sizeText(i.node), od ? od[1] : ""].filter(Boolean).join(", "));
      var type = "mouse", was = false;
      n.addEventListener("pointerdown", function (e) {
        type = e.pointerType || "mouse";
        was = body.sel.length === 1 && body.sel[0] === i.key;
        dragStart(e, i.key);
      });
      n.addEventListener("click", function (e) {
        if (body.dragged || body.renaming) { return; }
        if (e.target.closest(".wf-check")) { toggle(i.key); }
        else if (e.ctrlKey || e.metaKey) { toggle(i.key); }
        else if (e.shiftKey) { range(i.key); }
        else if (type !== "mouse" && was) { open(i.key); return; }
        else { only(i.key); }
        focusKey(i.key);
      });
      n.addEventListener("dblclick", function (e) { if (type === "mouse" && !e.target.closest(".wf-check") && !e.ctrlKey && !e.shiftKey) { open(i.key); } });
      ui.onMenu(n, function (at) { itemMenu(i.key, at); });
      return n;
    }

    /* ---- keyboard ---- */
    function selectAll() { select(body.m.items.map(function (i) { return i.key; })); focusKey(body.cur); }
    function neighbour(from, key) {
      var all = nodes(), i = all.indexOf(from), r = from.getBoundingClientRect();
      if (key === "Home") { return all[0]; }
      if (key === "End") { return all[all.length - 1]; }
      var rows = key === "ArrowUp" || key === "ArrowDown", step = key === "ArrowUp" || key === "ArrowLeft" ? -1 : 1;
      if (!rows) { return all[i + step]; }
      var best = null, score = 1e9;
      all.forEach(function (n) {
        var b = n.getBoundingClientRect(), dy = (b.top - r.top) * step;
        if (dy < 4) { return; }
        var v = dy * 1000 + Math.abs(b.left - r.left);
        if (v < score) { score = v; best = n; }
      });
      return best;
    }
    body.addEventListener("keydown", function (e) {
      if (e.defaultPrevented) { return; }
      var t = e.target, k = e.key, lk = k.toLowerCase(), ctrl = e.ctrlKey || e.metaKey, x = w();
      if (!x || !body.m) { return; }
      if (k === "Escape" && root.classList.contains("is-navopen")) { setDrawer(false); focusOn(navBtn); }
      else if (ctrl && !e.shiftKey && lk === "t") { newTab(); focusOn(tabs.querySelector("[aria-pressed='true']")); }
      else if (e.altKey && k === "ArrowLeft") { history(-1); refocus(); }
      else if (e.altKey && k === "ArrowRight") { history(1); refocus(); }
      else if (e.altKey && k === "ArrowUp") { goUp(); refocus(); }
      else if (e.altKey && e.shiftKey && lk === "p") { body.details = !body.details; refresh(); }
      else if (e.altKey && k === "Enter") { if (chosen().length === 1) { properties(ui, chosen()[0]); } }
      else if (t.tagName === "INPUT" || t.tagName === "TEXTAREA" || e.altKey) { return; }
      else if (ctrl && e.shiftKey && lk === "n") { newItem(true); }
      else if (ctrl && lk === "a") { selectAll(); }
      else if (ctrl && lk === "c") { if (chosen().length) { run("file_copy", { paths: chosen() }); } }
      else if (ctrl && lk === "x") { if (chosen().length) { run("file_cut", { paths: chosen() }); } }
      else if (ctrl && lk === "v") { if (ui.pc.s.clip.now && ui.pc.s.clip.now.files) { paste(); } }
      else if (ctrl && lk === "z") { if (run("file_undo").ok) { refocus(); } }
      else if (k === "Delete") { del(e.shiftKey); }
      else if (k === "F2") { if (chosen().length) { startRename(body.sel.indexOf(body.cur) >= 0 ? body.cur : chosen()[0]); } }
      else if (k === "Backspace") { history(-1); refocus(); }
      else if (t.classList.contains("wf-item")) {
        var key = t.getAttribute("data-key");
        if (k === "Enter") { if (body.sel.indexOf(key) < 0) { only(key); } open(key); }
        else if (k === " ") { if (ctrl) { toggle(key); } else { only(key); } }
        else if (/^(Arrow(Up|Down|Left|Right)|Home|End)$/.test(k)) {
          var to = neighbour(t, k);
          if (to) {
            var tk = to.getAttribute("data-key");
            if (e.shiftKey) { range(tk); } else if (ctrl) { select(body.sel, tk); } else { only(tk); }
            focusOn(to);
            to.scrollIntoView({ block: "nearest" });
          }
        } else { return; }
      } else if (t === list && k.indexOf("Arrow") === 0) { return; }
      else { return; }
      e.preventDefault(); e.stopPropagation();
    });

    /* ---- render ---- */
    function fillTabs(x) {
      var sig = JSON.stringify([x.data.tabs, x.data.tab]);
      if (sig === body.tabSig) { return; }
      body.tabSig = sig;
      var had = tabs.contains(DOC.activeElement);
      empty(tabs);
      x.data.tabs.forEach(function (p, n) {
        var box = el("div", "wf-tab" + (n === x.data.tab ? " is-on" : ""));
        var b = tool(ui, "wf-tab-go", PLACE_ICONS[p] || (ui.pc.s.fs[p] && ui.pc.s.fs[p].zip ? "file-zip" : "folder"), label(p), function () { if (n !== w().data.tab) { body.zipDir = ""; body.sel = []; run("tab_go", { n: n }); } }, true);
        b.setAttribute("aria-pressed", String(n === x.data.tab));
        var c = tool(ui, "wf-tool wf-tab-x", "close", "Close tab " + label(p), function () { closeTab(n); });
        box.appendChild(b); box.appendChild(c); tabs.appendChild(box);
      });
      tabs.appendChild(tool(ui, "wf-tool", "plus", "New tab", function () { newTab(); }));
      if (had) { focusOn(tabs.querySelector("[aria-pressed='true']")); }
    }
    function fillCrumbs(x, m) {
      var p = m.path, parts = [];
      if (p === "Home" || p === "This PC") { parts = [[p, p, ""]]; }
      else {
        parts.push(["This PC", "This PC", ""]);
        var made = "";
        p.split("/").forEach(function (n) { made = join(made, n); parts.push([made === "USB" ? label(made) : n, made, ""]); });
        if (body.zipDir) {
          var z = "";
          body.zipDir.split("/").forEach(function (n) { z = join(z, n); parts.push([n, p, z]); });
        }
      }
      var sig = JSON.stringify([parts, m.search]);
      if (sig === body.crumbSig) { return; }
      body.crumbSig = sig;
      empty(crumbs);
      crumbs.appendChild(ui.icon(m.search ? "search" : PLACE_ICONS[p] || "folder"));
      parts.forEach(function (c, i) {
        if (i) { crumbs.appendChild(ui.icon("chevron-right")); }
        var b = ui.button("wf-crumb", c[0], function () {
          if (c[1] === m.path) { body.zipDir = c[2]; if (w().data.search) { search.value = ""; doSearch(); } body.sel = []; refresh(); }
          else { go(c[1]); }
        });
        if (ui.pc.s.fs[c[1]] && ui.pc.s.fs[c[1]].d) { b.setAttribute("data-drop", c[1]); }
        if (i === parts.length - 1) { b.setAttribute("aria-current", "location"); }
        crumbs.appendChild(b);
      });
      crumbs.scrollLeft = crumbs.scrollWidth;
    }
    function fillNav(x) {
      var s = ui.pc.s, p = exPath(x), sig = JSON.stringify([p, s.dev.usb]);
      if (sig === body.navSig) { return; }
      body.navSig = sig;
      var a = DOC.activeElement, had = nav.contains(a) ? a.getAttribute("data-place") : null;
      empty(nav);
      ["Home", "OneDrive", "|", "Desktop", "Documents", "Downloads", "Pictures", "Music", "Videos", "|", "This PC", "USB"].forEach(function (place) {
        if (place === "|") { nav.appendChild(el("span", "wf-sep")); return; }
        if (place === "USB" ? !s.dev.usb : place !== "Home" && place !== "This PC" && !s.fs[place]) { return; }
        var row = el("div", "wf-navrow");
        var b = tool(ui, "wf-navitem", PLACE_ICONS[place], label(place), function () { go(place); }, true);
        b.setAttribute("data-place", place);
        if (s.fs[place]) { b.setAttribute("data-drop", place); }
        if (under(p, place)) { b.setAttribute("aria-current", "page"); }
        row.appendChild(b);
        if (place === "USB") {
          ui.onMenu(b, function (at) { ui.menu([{ label: "Open", icon: "open", fn: function () { go("USB"); } }, { label: "Eject", icon: "eject", fn: eject }], at); });
          row.appendChild(tool(ui, "wf-tool wf-eject", "eject", "Eject USB Drive", eject));
        }
        nav.appendChild(row);
      });
      if (had) { focusOn(nav.querySelector("[data-place='" + had + "']") || nav.querySelector("button")); }
    }
    function fillHead(x, m, view) {
      var sig = JSON.stringify([view, x.data.sort, x.data.desc, m.path === "Home" || m.path === "This PC"]);
      head.hidden = view !== "details";
      if (sig === body.headSig) { return; }
      body.headSig = sig;
      var a = DOC.activeElement, had = head.contains(a) ? a.getAttribute("data-by") : null;
      empty(head);
      head.appendChild(el("span", "wf-head-lead"));
      function col(cls, by, text) {
        var on = x.data.sort === by;
        var b = ui.button("wf-col " + cls, text, function () { run("sort", { by: by, desc: on ? !w().data.desc : false }); });
        b.setAttribute("data-by", by);
        b.setAttribute("aria-label", "Sort by " + text + (on ? (x.data.desc ? ", now Z to A" : ", now A to Z") : ""));
        if (on) { var i = ui.icon("chevron-down"); if (!x.data.desc) { i.classList.add("wf-flip"); } b.appendChild(i); }
        head.appendChild(b);
      }
      col("wf-col-name", "name", "Name");
      head.appendChild(el("span", "wf-col wf-col-od", "Status"));
      col("wf-col-date", "date", "Date modified");
      col("wf-col-type", "type", "Type");
      col("wf-col-size", "size", "Size");
      if (had) { focusOn(head.querySelector("[data-by='" + had + "']")); }
    }
    function update(x) {
      var s = ui.pc.s, p = exPath(x);
      /* history of each tab: a path that changed by itself is a new step */
      var h = body.hist[x.data.tab] || (body.hist[x.data.tab] = { back: [], fwd: [], last: null });
      if (h.last !== p) {
        if (h.last !== null) { h.back.push(h.last); h.fwd = []; }
        h.last = p;
      }
      var here = x.data.tab + "|" + p + "|" + (x.data.search || "");
      if (here !== body.here) {
        if (body.here !== undefined && here.split("|")[1] !== body.here.split("|")[1]) { body.zipDir = ""; }
        body.here = here; body.sel = []; body.cur = null; body.anchor = null; list.scrollTop = 0;
      }
      if (x.data.search !== body.seenSearch) {
        body.seenSearch = x.data.search;
        if (DOC.activeElement !== search || x.data.search) { if (search.value.trim() !== (x.data.search || "")) { search.value = x.data.search || ""; } }
      }
      var m = body.m = model(ui, body, x), view = x.data.view;
      search.placeholder = "Search " + label(p);
      search.setAttribute("aria-label", "Search " + label(p));
      fillTabs(x);
      fillCrumbs(x, m);
      fillNav(x);
      off(back, !h.back.length); off(fwd, !h.fwd.length); off(up, !body.zipDir && !parent(x));
      fillHead(x, m, view);
      list.className = "wf-list wf-list--" + view;
      list.setAttribute("aria-label", "Files in " + label(p));
      main.setAttribute("data-here", s.fs[p] && s.fs[p].d && !m.search ? p : "");
      var sig = JSON.stringify([view, body.zipDir, s.clip.now && s.clip.now.cut ? s.clip.now.files : 0, m.items.map(function (i) {
        return [i.key, i.name, i.node.kb, i.node.date, i.node.od, i.group, i.place];
      })]);
      var refocusList = false;
      if (sig !== body.sig && !body.renaming) {
        body.sig = sig;
        var had = list.contains(DOC.activeElement), at = had ? nodes().indexOf(DOC.activeElement) : -1;
        empty(list);
        var box = list, group = null;
        m.items.forEach(function (i) {
          if (m.sections && i.group !== group) {
            group = i.group;
            box = el("div", "wf-group");
            box.setAttribute("role", "group"); box.setAttribute("aria-label", group);
            var title = el("p", "wf-group-name", group); title.setAttribute("aria-hidden", "true");
            box.appendChild(title);
            list.appendChild(box);
          }
          box.appendChild(itemNode(i, view, m));
        });
        var keys = m.items.map(function (i) { return i.key; });
        body.sel = body.sel.filter(function (k) { return keys.indexOf(k) >= 0; });
        if (keys.indexOf(body.cur) < 0) { var n = nodes()[Math.max(0, Math.min(at, keys.length - 1))]; body.cur = at >= 0 && n ? n.getAttribute("data-key") : null; }
        refocusList = had;   // after paint: only then can the new items take the focus
      }
      none.textContent = m.items.length ? "" : m.search ? "No items match your search." : "This folder is empty.";
      none.hidden = !!m.items.length;
      plug.hidden = !(p === "This PC" && !m.search && !s.dev.usb && s.stick && Object.keys(s.stick).length);
      paint();
      if (refocusList) { focusKey(body.cur); }
    }
    body.update = update;
    body.focusList = function () { if (!body.renaming) { focusKey(body.cur); } };
  }

  WC.app("explorer", {
    icon: "explorer", w: 780, h: 480,
    title: function (w) { return w.data.tabs ? label(w.data.tabs[w.data.tab]) + " - File Explorer" : "File Explorer"; },
    make: makeExplorer,
    update: function (win, body) { body.update(win); },
    focus: function (win, body) { if (!body.contains(DOC.activeElement)) { body.focusList(); } }
  });

  /* ---------- 4. Notepad ---------- */

  var STAMP = "15:40 12/10/2026";

  function textChooser(ui, start, fn) {
    var s = ui.pc.s;
    var files = Object.keys(s.fs).filter(function (k) { return !s.fs[k].d && s.fs[k].t !== undefined; }).sort(function (a, b) { return low(a) < low(b) ? -1 : 1; });
    var list = radioList(ui, files.map(function (p) { return { value: p, label: base(p) + "  (" + where(dirOf(p)) + ")", icon: "file-text" }; }), start, "Text files");
    ui.dialog({ title: "Open", node: list.node, buttons: [{ label: "Open", main: true, fn: function () { var v = list.value(); if (v) { later(function () { fn(v); }); } } }, { label: "Cancel" }] });
    focusOn(list.node.querySelector("input:checked"));
  }

  function makeNotepad(win, body, ui) {
    var id = win.id, el = ui.el, timer = null, pending = false;
    var root = el("div", "wf-np");
    var menubar = el("div", "wf-menubar");
    menubar.setAttribute("role", "toolbar"); menubar.setAttribute("aria-label", "Notepad menus");
    var ta = el("textarea", "wf-np-text");
    ta.setAttribute("aria-label", "Text of the note");
    ta.spellcheck = false; ta.autocomplete = "off"; ta.setAttribute("autocapitalize", "off"); ta.setAttribute("autocorrect", "off");
    var status = el("div", "wf-status");
    var pos = el("span"), count = el("span"), saved = el("span");
    status.appendChild(pos); status.appendChild(count); status.appendChild(saved);

    function w() { return winById(ui, id); }
    function flush() {
      G.clearTimeout(timer);
      if (!pending) { return; }
      pending = false;
      var x = w();
      if (!x || ta.value === x.data.text) { return; }
      body.synced = ta.value;
      if (!ui.act("note_type", { id: id, text: ta.value }).ok) { body.synced = x.data.text; ta.value = x.data.text; }
    }
    function act(name, args) { flush(); var a = args || {}; a.id = id; return ui.act(name, a); }
    function dirty() { var x = w(); return !!x && (ta.value !== x.data.saved); }
    function sel() { return ta.value.slice(ta.selectionStart, ta.selectionEnd); }
    function caret(n) { focusOn(ta); ta.setSelectionRange(n, n); info(); }
    function type(text, at) { ta.value = text; pending = true; flush(); if (at !== undefined) { caret(at); } }
    function copy() { flush(); if (sel()) { ui.act("copy_text", { text: sel() }); } else { ui.act("copy_text", { text: "" }); } }
    function cut() {
      flush();
      var t = sel(), a = ta.selectionStart, b = ta.selectionEnd;
      if (!t) { ui.act("cut_text", { text: "", id: id }); return; }
      /* cut_text removes the first match; for a later match, copy and remove by hand */
      if (ta.value.indexOf(t) === a) { if (act("cut_text", { text: t }).ok) { caret(a); } }
      else if (ui.act("copy_text", { text: t }).ok) { type(ta.value.slice(0, a) + ta.value.slice(b), a); }
    }
    function paste() {
      flush();
      var a = ta.selectionStart, b = ta.selectionEnd, c = ui.pc.s.clip.now;
      if (a !== b && c && c.text) { type(ta.value.slice(0, a) + ta.value.slice(b), a); }
      if (act("paste_text", { at: a }).ok) { caret(a + ui.pc.s.clip.now.text.length); }
    }
    function step(name) { if (act(name).ok) { caret(ta.value.length); } }
    function save(after) {
      flush();
      var x = w();
      if (!x.data.path) { saveAs(after); return; }
      if (ui.act("note_save", { id: id }).ok) { ui.announce("Saved"); if (after) { later(after); } }
    }
    function saveAs(after, folder, name) {
      flush();
      var x = w();
      pickFolder(ui, { title: "Save as", start: folder || (x.data.path ? dirOf(x.data.path) : "Documents"), name: name !== undefined ? name : x.data.path ? base(x.data.path) : "Untitled.txt" }, function (dir, n) {
        n = String(n).trim();
        var full = join(dir, /\.[^.]+$/.test(n) ? n : n + ".txt"), old = n && findKey(ui.pc.s, full), y = w();
        function go(replace) {
          if (!ui.act("note_save_as", { id: id, path: join(dir, n), replace: replace }).ok) { return false; }
          ui.announce("Saved"); if (after) { later(after); }
          return true;
        }
        if (old && !ui.pc.s.fs[old].d && !(y.data.path && low(old) === low(y.data.path))) {
          later(function () {
            ui.dialog({ title: "Confirm Save As", text: base(full) + " already exists. Do you want to replace it?",
              buttons: [{ label: "Yes", fn: function () { go(true); } }, { label: "No", main: true, fn: function () { later(function () { saveAs(after, dir, n); }); } }] });
          });
          return true;
        }
        return go(false);
      });
    }
    function open() {
      flush();
      var x = w();
      textChooser(ui, x.data.path, function (path) { flush(); ui.act("note_open", { path: path }); });
    }
    function close() { var x = w(); if (x) { ui.act("close", { id: id, app: "notepad" }); } }
    /* true: close now. false: a question is on screen */
    function mayClose() {
      flush();
      var x = w();
      if (!x || !dirty() || ui.pc.s.run.some(function (r) { return r.app === "notepad" && r.stuck; })) { return true; }
      ui.dialog({ title: "Notepad", text: "Do you want to save changes to " + (x.data.path ? base(x.data.path) : "Untitled") + "?",
        buttons: [{ label: "Save", main: true, fn: function () { later(function () { save(close); }); } }, { label: "Don't save", fn: close }, { label: "Cancel" }] });
      return false;
    }
    function exit() { if (mayClose()) { close(); } }
    body.mayClose = mayClose;

    function fileItems() {
      return [{ label: "New window", icon: "plus", fn: function () { flush(); ui.act("open", { app: "notepad" }); } },
        { label: "Open", icon: "open", key: "Ctrl+O", fn: open },
        { label: "Save", icon: "save", key: "Ctrl+S", fn: function () { save(); } },
        { label: "Save as", icon: "save", key: "Ctrl+Shift+S", fn: function () { saveAs(); } },
        { sep: true },
        { label: "Print", icon: "print", fn: function () {
          flush();
          var x = w();
          print(ui, x.data.path || "Untitled");
        } },
        { sep: true },
        { label: "Exit", icon: "close", fn: exit }];
    }
    function editItems() {
      flush();
      var x = w(), c = ui.pc.s.clip.now, has = !!sel();
      return [{ label: "Undo", icon: "undo", key: "Ctrl+Z", off: !x.data.undo.length, fn: function () { step("undo"); } },
        { label: "Redo", icon: "redo", key: "Ctrl+Y", off: !x.data.redo.length, fn: function () { step("redo"); } },
        { sep: true },
        { label: "Cut", icon: "cut", key: "Ctrl+X", off: !has, fn: cut },
        { label: "Copy", icon: "copy", key: "Ctrl+C", off: !has, fn: copy },
        { label: "Paste", icon: "paste", key: "Ctrl+V", off: !(c && c.text), fn: paste },
        { label: "Delete", icon: "delete", key: "Del", off: !has, fn: function () { var a = ta.selectionStart; type(ta.value.slice(0, a) + ta.value.slice(ta.selectionEnd), a); } },
        { sep: true },
        { label: "Select all", icon: "check", key: "Ctrl+A", fn: function () { focusOn(ta); ta.select(); } },
        { label: "Time/Date", icon: "clock-line", fn: function () { var a = ta.selectionStart; type(ta.value.slice(0, a) + STAMP + ta.value.slice(ta.selectionEnd), a + STAMP.length); } }];
    }
    var fileBtn = ui.button("wf-menu", "File", function () { ui.menu(fileItems(), fileBtn); });
    var editBtn = ui.button("wf-menu", "Edit", function () { ui.menu(editItems(), editBtn); });
    [fileBtn, editBtn].forEach(function (b) { b.setAttribute("aria-haspopup", "menu"); menubar.appendChild(b); });
    menubar.appendChild(tool(ui, "wf-tool wf-np-save", "save", "Save", function () { save(); }));
    root.appendChild(menubar); root.appendChild(ta); root.appendChild(status);
    body.appendChild(root);

    function info() {
      var v = ta.value, at = v.slice(0, ta.selectionStart).split("\n");
      var lines = v.split("\n").length, x = w();
      pos.textContent = "Ln " + at.length + ", Col " + (at[at.length - 1].length + 1);
      count.textContent = lines + (lines === 1 ? " line, " : " lines, ") + v.length + (v.length === 1 ? " character" : " characters");
      saved.textContent = x && v !== x.data.saved ? "● Not saved" : x && x.data.path ? "Saved" : "";
    }
    ta.addEventListener("input", function () { pending = true; info(); G.clearTimeout(timer); timer = G.setTimeout(flush, 500); });
    ["keyup", "click", "select"].forEach(function (t) { ta.addEventListener(t, info); });
    ta.addEventListener("blur", flush);
    ta.addEventListener("copy", function (e) { e.preventDefault(); copy(); });
    ta.addEventListener("cut", function (e) { e.preventDefault(); cut(); });
    ta.addEventListener("paste", function (e) { e.preventDefault(); paste(); });
    ta.addEventListener("drop", function (e) { e.preventDefault(); });
    body.addEventListener("keydown", function (e) {
      var k = e.key.toLowerCase(), ctrl = (e.ctrlKey || e.metaKey) && !e.altKey;
      if (!ctrl) { return; }
      if (k === "s") { if (e.shiftKey) { saveAs(); } else { save(); } }
      else if (k === "o") { open(); }
      else if (k === "p") { flush(); print(ui, w().data.path || "Untitled"); }
      else if (e.target !== ta) { return; }
      else if (k === "z" && !e.shiftKey) { step("undo"); }
      else if (k === "y" || (k === "z" && e.shiftKey)) { step("redo"); }
      else if (k === "c") { copy(); }
      else if (k === "x") { cut(); }
      else if (k === "v") { paste(); }
      else { return; }
      e.preventDefault(); e.stopPropagation();
    });

    /* Before any other act: a press anywhere else sends what was typed */
    body.outside = function (e) { if (e.target !== ta) { flush(); } };
    DOC.addEventListener("pointerdown", body.outside, true);

    /* The shell has no "before close" hook yet: catch this window's Close button and Alt+F4 here */
    later(function () {
      var frame = body.parentNode;
      if (!frame) { return; }
      frame.addEventListener("click", function (e) {
        if (e.target.closest(".win-cap-close") && !mayClose()) { e.preventDefault(); e.stopPropagation(); }
      }, true);
      frame.addEventListener("keydown", function (e) {
        if (e.altKey && e.key === "F4" && !mayClose()) { e.preventDefault(); e.stopPropagation(); }
      }, true);
    });

    body.update = function (x) {
      if (x.data.text !== body.synced) {
        body.synced = x.data.text;
        if (ta.value !== x.data.text) { ta.value = x.data.text; }
        pending = false;
      }
      info();
    };
    body.stop = function () { G.clearTimeout(timer); pending = false; DOC.removeEventListener("pointerdown", body.outside, true); };
    body.focusText = function () { if (!ui.touch) { focusOn(ta); } };
  }

  WC.app("notepad", {
    icon: "notepad", w: 560, h: 420,
    title: function (w) { var d = w.data; return (d.text !== d.saved ? "*" : "") + (d.path ? base(d.path) : "Untitled") + " - Notepad"; },
    make: makeNotepad,
    update: function (win, body) { body.update(win); },
    focus: function (win, body) { if (!body.contains(DOC.activeElement)) { body.focusText(); } },
    beforeClose: function (win, body) { return body.mayClose(); },
    close: function (win, body) { body.stop(); }
  });

  /* ---------- 5. Recycle Bin, and desktop icons ---------- */

  function makeBin(win, body, ui) {
    var el = ui.el, sel = [], cur = 0, anchor = 0, sig = null;
    var root = el("div", "wf-bin");
    var cmd = el("div", "wf-cmd");
    cmd.setAttribute("role", "toolbar"); cmd.setAttribute("aria-label", "Recycle Bin commands");
    function command(icon, text, fn) {
      var b = tool(ui, "wf-tool wf-tool--text", icon, text, function () { if (!isOff(b)) { fn(); } }, true);
      cmd.appendChild(b);
      return b;
    }
    var bRestore = command("restore", "Restore", restore);
    var bAll = command("undo", "Restore all", function () {
      ui.pc.s.bin.slice().reverse().forEach(function (i) { ui.act("bin_restore", { path: i.path }); });
      sel = [];
    });
    var bDel = command("close", "Delete", remove);
    var bEmpty = command("delete", "Empty Recycle Bin", function () {
      ui.dialog({ title: "Empty Recycle Bin", text: "Delete everything in the Recycle Bin for good? You cannot get it back.",
        buttons: [{ label: "Yes", fn: function () { ui.act("bin_empty"); sel = []; } }, { label: "No", main: true }] });
    });
    var list = el("div", "wf-list wf-list--bin");
    list.setAttribute("role", "listbox"); list.setAttribute("aria-multiselectable", "true"); list.setAttribute("aria-label", "Deleted items");
    var none = el("p", "wf-none", "The Recycle Bin is empty.");
    var status = el("div", "wf-status");
    root.appendChild(cmd); root.appendChild(list); root.appendChild(none); root.appendChild(status);
    body.appendChild(root);

    function paths() { return sel.map(function (i) { return ui.pc.s.bin[i].path; }); }
    function restore() {
      var p = paths();
      sel = [];
      p.forEach(function (x) { if (ui.act("bin_restore", { path: x }).ok) { ui.announce(base(x) + " restored"); } });
    }
    function remove() {
      var p = paths();
      if (!p.length) { return; }
      ui.dialog({ title: "Delete for good?", text: "Delete " + (p.length === 1 ? "\"" + base(p[0]) + "\"" : "these " + p.length + " items") + " for good? You cannot get it back.",
        buttons: [{ label: "Yes", fn: function () { sel = []; ui.act("delete_forever", { paths: p, bin: true }); } }, { label: "No", main: true }] });
    }
    function rows() { return Array.prototype.slice.call(list.children); }
    function paint() {
      rows().forEach(function (n, i) { n.setAttribute("aria-selected", String(sel.indexOf(i) >= 0)); n.tabIndex = i === cur ? 0 : -1; });
      var total = ui.pc.s.bin.length;
      off(bRestore, !sel.length); off(bDel, !sel.length); off(bAll, !total); off(bEmpty, !total);
      status.textContent = total + (total === 1 ? " item" : " items") + (sel.length ? "    " + sel.length + " selected" : "");
    }
    function pick(i, e) {
      if (e.ctrlKey || e.metaKey || (e.target.closest && e.target.closest(".wf-check"))) { var k = sel.indexOf(i); if (k >= 0) { sel.splice(k, 1); } else { sel.push(i); } anchor = i; }
      else if (e.shiftKey) { sel = []; for (var j = Math.min(anchor, i); j <= Math.max(anchor, i); j++) { sel.push(j); } }
      else { sel = [i]; anchor = i; }
      cur = i; paint();
    }
    function menuFor(i, at) {
      if (sel.indexOf(i) < 0) { sel = [i]; anchor = i; }
      cur = i; paint(); focusOn(rows()[i]);
      ui.menu([{ label: "Restore", icon: "restore", fn: restore }, { label: "Delete", icon: "delete", key: "Delete", fn: remove }], at);
    }
    list.addEventListener("keydown", function (e) {
      var n = rows(), i = n.indexOf(e.target), k = e.key;
      if (i < 0) { return; }
      if ((e.ctrlKey || e.metaKey) && k.toLowerCase() === "a") { sel = n.map(function (x, j) { return j; }); paint(); }
      else if (k === "ArrowDown" || k === "ArrowUp" || k === "Home" || k === "End") {
        var to = k === "Home" ? 0 : k === "End" ? n.length - 1 : Math.max(0, Math.min(n.length - 1, i + (k === "ArrowDown" ? 1 : -1)));
        if (e.ctrlKey) { cur = to; paint(); } else { pick(to, e); }
        focusOn(rows()[to]);
      }
      else if (k === " ") { pick(i, e); }
      else if (k === "Delete") { if (sel.indexOf(i) < 0) { sel = [i]; } remove(); }
      else if (k === "Enter") { if (sel.indexOf(i) < 0) { pick(i, e); } menuFor(i, n[i]); }
      else { return; }
      e.preventDefault(); e.stopPropagation();
    });
    body.update = function () {
      var bin = ui.pc.s.bin, now = JSON.stringify(bin.map(function (i) { return [i.path, i.node.date]; }));
      if (now !== sig) {
        sig = now;
        var had = list.contains(DOC.activeElement);
        empty(list);
        sel = []; cur = Math.max(0, Math.min(cur, bin.length - 1));
        bin.forEach(function (b, i) {
          var n = el("div", "wf-item"), from = dirOf(b.path) ? where(dirOf(b.path)) : "This PC";
          n.setAttribute("role", "option");
          var check = el("span", "wf-check"); check.setAttribute("aria-hidden", "true"); check.appendChild(ui.icon("check"));
          n.appendChild(check);
          n.appendChild(ui.icon(b.node.d ? "folder" : b.node.zip ? "file-zip" : ext(b.path) === "txt" ? "file-text" : /^(jpe?g|png)$/.test(ext(b.path)) ? "file-image" : "file-other"));
          var text = el("span", "wf-text");
          text.appendChild(el("span", "wf-name", base(b.path)));
          text.appendChild(el("span", "wf-sub", "From: " + from));
          text.appendChild(el("span", "wf-sub", "Modified: " + dateText(b.node.date)));
          n.appendChild(text);
          n.setAttribute("aria-label", base(b.path) + ", from " + from + ", " + dateText(b.node.date));
          n.addEventListener("click", function (e) { pick(i, e); focusOn(n); });
          ui.onMenu(n, function (at) { menuFor(i, at); });
          list.appendChild(n);
        });
        paint();
        if (had) { focusOn(rows()[cur] || cmd.querySelector("button")); }
      }
      none.hidden = !!bin.length;
      paint();
    };
  }

  WC.app("bin", {
    title: "Recycle Bin", w: 620, h: 420,
    make: makeBin,
    update: function (win, body) { body.update(); },
    focus: function (win, body) { if (!body.contains(DOC.activeElement)) { focusOn(body.querySelector(".wf-item[tabindex='0']") || body.querySelector("button")); } },
    /* extra items on a desktop icon (the shell already gives Open, Cut, Copy, Rename and Delete) */
    menuFor: function (path, ui) {
      var n = ui.pc.s.fs[path];
      if (!n) { return []; }
      function to(copy) {
        return function () {
          pickFolder(ui, { title: copy ? "Copy to..." : "Move to...", start: "Documents", ok: copy ? "Copy here" : "Move here" }, function (dir) {
            return ui.act(copy ? "copy" : "move", { paths: [path], to: dir }).ok;
          });
        };
      }
      var items = [{ label: "Move to... (for touch)", icon: "forward", fn: to(false) }, { label: "Copy to... (for touch)", icon: "copy", fn: to(true) },
        { label: "Compress to ZIP file", icon: "file-zip", fn: function () { compress(ui, [path]); } }];
      if (n.zip) { items.push({ label: "Extract all...", icon: "extract", fn: function () { extractDialog(ui, path, function (folder) { if (folder) { ui.act("open", { app: "explorer", path: folder }); } }); } }); }
      items.push({ label: "Properties", icon: "info", fn: function () { properties(ui, path); } });
      return items;
    }
  });

  /* ---------- 6. Photos ---------- */

  function svg(inner) { return "<svg viewBox='0 0 320 200' preserveAspectRatio='xMidYMid meet' aria-hidden='true' focusable='false'>" + inner + "</svg>"; }
  function rect(x, y, w, h, fill, r) { return "<rect x='" + x + "' y='" + y + "' width='" + w + "' height='" + h + "' rx='" + (r || 0) + "' fill='" + fill + "'/>"; }
  function dot(x, y, r, fill) { return "<circle cx='" + x + "' cy='" + y + "' r='" + r + "' fill='" + fill + "'/>"; }
  var SCENES = {
    foyer: { alt: "Drawing of the cinema foyer with a ticket desk", draw: function () {
      var o = rect(0, 0, 320, 200, "#f3dfc1") + rect(0, 140, 320, 60, "#8a3b4a") + rect(22, 28, 62, 86, "#2b3a67", 4) + rect(30, 38, 46, 40, "#f4b63c", 3) + rect(236, 28, 62, 86, "#2b3a67", 4) + dot(267, 60, 18, "#f7e7a9") + dot(276, 54, 16, "#2b3a67");
      o += rect(116, 34, 88, 22, "#b3261e", 6) + "<text x='160' y='50' font-size='14' font-weight='700' text-anchor='middle' fill='#fff' font-family='sans-serif'>TICKETS</text>";
      o += dot(160, 90, 14, "#c98a62") + rect(143, 104, 34, 30, "#1f6f6a", 8) + rect(92, 122, 136, 52, "#a86a32", 6) + rect(86, 116, 148, 12, "#5d3a1c", 4) + rect(108, 138, 40, 24, "#c98a4a", 3) + rect(172, 138, 40, 24, "#c98a4a", 3) + rect(182, 100, 24, 16, "#30343f", 3);
      return o;
    } },
    screen: { alt: "Drawing of a cinema screen with rows of red seats", draw: function () {
      var o = rect(0, 0, 320, 200, "#151828") + rect(44, 18, 232, 90, "#e9edf7", 4) + "<path d='M44 108 100 58l40 34 40-46 96 62Z' fill='#6f8fd0'/>" + dot(232, 42, 13, "#f4b63c") + rect(20, 12, 20, 104, "#8a1f2d", 6) + rect(280, 12, 20, 104, "#8a1f2d", 6);
      [[126, 8, 24], [150, 7, 29], [176, 6, 36]].forEach(function (row) {
        var w = row[2], total = row[1] * (w + 6), x = (320 - total) / 2;
        for (var i = 0; i < row[1]; i++) { o += rect(x + i * (w + 6), row[0], w, 22, "#b3364a", 7) + rect(x + i * (w + 6) + 3, row[0] + 12, w - 6, 10, "#8a2236", 3); }
      });
      return o;
    } },
    popcorn: { alt: "Drawing of a striped box full of popcorn", draw: function () {
      var o = rect(0, 0, 320, 200, "#2f4b7c"), pts = [[122, 72], [145, 58], [170, 62], [194, 70], [133, 84], [158, 76], [183, 84], [208, 88], [112, 90], [160, 48], [138, 68], [186, 56]];
      pts.forEach(function (p, i) { o += dot(p[0], p[1], 15, i % 3 ? "#fff3c4" : "#f7dd86") + dot(p[0] + 5, p[1] - 5, 5, "#fffbe8"); });
      o += "<path d='M100 90h120l-17 96h-86Z' fill='#f7f2e8'/><path d='M100 90h24l7 96h-14ZM148 90h24l-4 96h-16ZM196 90h24l-17 96h-14Z' fill='#c22f2f'/>" + rect(96, 86, 128, 12, "#a32222", 5);
      return o + dot(60, 176, 8, "#fff3c4") + dot(248, 180, 9, "#f7dd86") + dot(266, 168, 7, "#fff3c4");
    } },
    other: { alt: "Drawing of hills under a moon", draw: function () {
      return rect(0, 0, 320, 200, "#8fc0e8") + dot(246, 52, 24, "#fff6cf") + "<path d='M0 150 90 76l70 62 62-40 98 66v36H0Z' fill='#4f8a5b'/><path d='M0 170q90-30 180 0t140-6v36H0Z' fill='#356b45'/>";
    } }
  };
  function picture(path, s) {
    var other = WC.own(s, "picture");   // another world's own pictures
    if (other) { return other(base(path)); }
    var n = low(base(path)), k = /foyer|ticket|lobby/.test(n) ? "foyer" : /popcorn|snack/.test(n) ? "popcorn" : /screen \d|cinema|seat/.test(n) ? "screen" : "other";
    return { svg: svg(SCENES[k].draw()), alt: SCENES[k].alt };
  }
  function images(s, dir) { return kids(s, dir).filter(function (k) { return !s.fs[k].d && /^(jpe?g|png)$/.test(ext(k)); }).sort(function (a, b) { return low(a) < low(b) ? -1 : 1; }); }

  function makePhotos(win, body, ui) {
    var el = ui.el, root = el("div", "wf-photos"), path = null, shown = "";
    var cmd = el("div", "wf-cmd");
    cmd.setAttribute("role", "toolbar"); cmd.setAttribute("aria-label", "Photo commands");
    var name = el("span", "wf-photo-name");
    var bPrint = tool(ui, "wf-tool wf-tool--text", "print", "Print", function () { if (path) { print(ui, path); } }, true);
    cmd.appendChild(name); cmd.appendChild(bPrint);
    var stage = el("div", "wf-stage");
    var pic = el("div", "wf-pic");
    pic.setAttribute("role", "img");
    var prev = tool(ui, "wf-tool wf-arrow", "back", "Previous picture", function () { step(-1); });
    var next = tool(ui, "wf-tool wf-arrow", "forward", "Next picture", function () { step(1); });
    stage.appendChild(prev); stage.appendChild(pic); stage.appendChild(next);
    var status = el("div", "wf-status");
    root.appendChild(cmd); root.appendChild(stage); root.appendChild(status);
    body.appendChild(root);
    function step(d) {
      var list = path ? images(ui.pc.s, dirOf(path)) : [];
      if (list.length < 2) { return; }
      var i = list.indexOf(path);
      ui.act("open", { app: "photos", path: list[(i + d + list.length) % list.length] });
    }
    body.addEventListener("keydown", function (e) {
      if (e.ctrlKey && e.key.toLowerCase() === "p") { if (path) { print(ui, path); } }
      else if (e.ctrlKey || e.altKey || e.metaKey || (e.key !== "ArrowLeft" && e.key !== "ArrowRight")) { return; }
      else { step(e.key === "ArrowLeft" ? -1 : 1); }
      e.preventDefault(); e.stopPropagation();
    });
    body.update = function (w) {
      var s = ui.pc.s;
      path = w.data.path ? findKey(s, w.data.path) : images(s, "Pictures")[0] || null;
      var list = path ? images(s, dirOf(path)) : [];
      var now = path + "|" + list.join();
      if (now === shown) { return; }
      shown = now;
      if (path) {
        var p = picture(path, s);
        pic.innerHTML = p.svg;
        pic.setAttribute("aria-label", p.alt);
      } else { pic.innerHTML = ""; pic.setAttribute("aria-label", "No picture"); }
      name.textContent = path ? base(path) : "No pictures";
      off(prev, list.length < 2); off(next, list.length < 2); off(bPrint, !path);
      status.textContent = path ? (list.indexOf(path) + 1) + " of " + list.length + " in " + where(dirOf(path)) : "Put a picture in the Pictures folder to see it here.";
    };
  }

  WC.app("photos", {
    title: "Photos", icon: "photos", w: 560, h: 420,
    make: makePhotos,
    update: function (win, body) { body.update(win); },
    focus: function (win, body) { if (!body.contains(DOC.activeElement)) { focusOn(body.querySelector(".wf-arrow")); } }
  });
}(window));
