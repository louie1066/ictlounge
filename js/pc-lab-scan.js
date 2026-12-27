/* Activity "scan": copy a paper page with a flatbed scanner and save it (contract: js/pc-lab.js).
   cfg: {lab:"scan", page:"Seed order form", colour:"colour", dpi:150} (the last two are how the settings start; both can be left out).
   Acts: lid{open}, place{way:"down"|"up"}, settings{colour:"colour"|"grey", dpi:150|300|600}, preview{}, scan{}, save{name, as:"pdf"|"jpg"}.
   State: lid (true = open), page ("off"|"down"), colour, dpi, previewed, scanned, saved (null or {name, as}), done. */
(function (G) {
  "use strict";
  var Lab = G.PcLab;

  /* ---------- 1. Rules ---------- */

  var DPI = { 150: "150 is fine for reading on a screen.", 300: "300 is best for most pages and for printing.", 600: "600 shows tiny details, but the file is much bigger." };
  function title(cfg) { return cfg.page || "Seed order form"; }
  function ready(s) {   // the scanner can only read a page that is on the glass, in the dark
    if (s.page !== "down") { Lab.no("There is no page on the glass yet. Open the lid and put the page in."); }
    if (s.lid) { Lab.no("Close the lid first. It keeps the light out and holds the page flat."); }
  }
  function settle(s) { s.done = s.scanned && !!s.saved; }

  var acts = {
    lid: function (s, a) {
      var open = !!a.open;
      if (s.lid === open) { Lab.no("The lid is already " + (open ? "open." : "closed.")); }
      s.lid = open;
      return open ? "The lid is open. You can see the glass." : s.page === "down" ? "The lid is closed over the page." : "The lid is closed. The glass is empty.";
    },
    place: function (s, a) {
      if (a.way !== "down" && a.way !== "up") { Lab.no("Choose which way the page faces."); }
      if (s.page === "down") { Lab.no("The page is already on the glass."); }
      if (!s.lid) { Lab.no("Open the lid first."); }
      if (a.way === "up") { Lab.no("Turn the page over. The scanner looks up through the glass, so the glass must see the printed side."); }
      s.page = "down";
      return "The page is face down on the glass, in the corner. Now close the lid.";
    },
    settings: function (s, a) {
      var text = [], was = s.colour + s.dpi, dpi = Number(a.dpi);
      if (a.colour === undefined && a.dpi === undefined) { Lab.no("Choose a setting to change."); }
      if (a.colour !== undefined && a.colour !== "colour" && a.colour !== "grey") { Lab.no("There is no colour setting like that."); }
      if (a.dpi !== undefined && !DPI[dpi]) { Lab.no("There is no detail setting like that. Choose 150, 300 or 600."); }
      if (a.colour !== undefined) { s.colour = a.colour; text.push(a.colour === "grey" ? "The scan will be in shades of grey." : "The scan will be in colour."); }
      if (a.dpi !== undefined) { s.dpi = dpi; text.push(DPI[dpi]); }
      if (s.scanned && was !== s.colour + s.dpi) { s.scanned = false; text.push("Scan again to use the new setting."); }
      settle(s);
      return text.join(" ");
    },
    preview: function (s) {
      ready(s);
      s.previewed = true;
      return "This is a quick look. The page is straight and nothing is cut off. Now scan it.";
    },
    scan: function (s) {
      ready(s);
      s.scanned = true;
      s.saved = null;
      settle(s);
      return "The page is scanned. Now give it a name and save it.";
    },
    save: function (s, a) {
      var name = String(a.name === undefined ? "" : a.name).trim();
      if (!s.scanned) { Lab.no("There is no scan to save yet. Scan the page first."); }
      if (a.as !== "pdf" && a.as !== "jpg") { Lab.no("Choose PDF or JPG first."); }
      name = name.replace(new RegExp("\\." + a.as + "$", "i"), "").trim();
      if (!name) { Lab.no("Type a name for the file, so you can find it again."); }
      if (/[\\\/:*?"<>|]/.test(name)) { Lab.no("A file name cannot have any of these in it: \\ / : * ? \" < > |"); }
      s.saved = { name: name, as: a.as };
      settle(s);
      return "Saved as " + name + "." + a.as + ". " + (a.as === "pdf" ? "PDF is a good choice for forms and letters." : "JPG is a good choice for photos and pictures.");
    }
  };

  /* ---------- 2. Drawing ---------- */

  var uid = 0;
  function R(x, y, w, h, f, r, s, sw, e) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + (r || 0) + '" fill="' + f + '"' + (s ? ' stroke="' + s + '" stroke-width="' + (sw || 2) + '"' : "") + (e || "") + "/>"; }
  function P(d, f, s, sw, e) { return '<path d="' + d + '" fill="' + (f || "none") + '"' + (s ? ' stroke="' + s + '" stroke-width="' + (sw || 2) + '" stroke-linecap="round" stroke-linejoin="round"' : "") + (e || "") + "/>"; }
  function grad(id, a, b) { return '<linearGradient id="' + id + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + a + '"/><stop offset="1" stop-color="' + b + '"/></linearGradient>'; }

  function sheet() {   // the printed side, 100 x 130
    var out = R(0, 0, 100, 130, "#ffffff", 2, "#94a3b8", 1.5) + R(8, 9, 58, 8, "#166534", 2) + R(8, 22, 40, 4, "#64748b", 2), i;
    out += P("M82 34V20", "", "#15803d", 2.5) + P("M82 30q-9 0 -10 -8q9 0 10 8ZM82 27q8 -1 9 -9q-9 1 -9 9Z", "#22c55e") + '<circle cx="82" cy="14" r="5" fill="#f59e0b"/>';
    for (i = 0; i < 5; i++) { out += R(8, 42 + i * 13, 84, 13, i % 2 ? "#ffffff" : "#e8f5e9", 0, "#94a3b8", 0.8) + R(12, 46 + i * 13, 36 - i % 3 * 7, 4, "#475569", 2) + R(66, 46 + i * 13, 16 - i % 2 * 5, 4, "#475569", 2); }
    return out + P("M10 121q5 -9 9 -2t8 -2t9 1", "", "#1d4ed8", 1.8) + R(62, 114, 30, 9, "#fde68a", 2, "#b45309", 0.8);
  }

  function machine(s, p, busy) {
    var out = "<defs>" + grad(p + "wall", "#f8fafc", "#dbe5f3") + grad(p + "body", "#64748b", "#2b364a") + grad(p + "lid", "#eef2f7", "#b8c3d4") + grad(p + "glass", "#cfeaf5", "#7fb6cc") + "</defs>";
    out += R(0, 0, 480, 270, "url(#" + p + "wall)", 14) + '<ellipse cx="190" cy="246" rx="172" ry="13" fill="#94a3b8" opacity=".5"/>';
    if (s.lid) {   // the lid stands up behind the glass: its soft white side faces us
      out += P("M66 124L78 18Q79 10 88 10H292Q301 10 302 18L314 124Z", "url(#" + p + "lid)", "#64748b", 2.5) + P("M80 116L90 24H290L300 116Z", "#ffffff", "#cbd5e1", 1.5) + P("M96 124v8M284 124v8", "", "#334155", 9);
    }
    // the flat bed: top surface, glass, front
    out += P("M66 130H314L350 208H30Z", "#475569", "#1e293b", 2.5);
    if (s.lid) {
      out += P("M84 140H296L320 198H60Z", "url(#" + p + "glass)", "#e2e8f0", 2) + P("M108 140h30L104 198H70Z", "#ffffff", "", 0, ' opacity=".35"');
      if (s.page === "down") { out += P("M170 141H295L318 196H176Z", "#ffffff", "#94a3b8", 1.5); }
      out += P("M296 134l10 0 4 9", "", "#fbbf24", 4);   // the corner mark
    } else {
      out += P("M62 122Q64 116 72 116H308Q316 116 318 122L352 200Q354 208 346 208H34Q26 208 28 200Z", "url(#" + p + "lid)", "#64748b", 2.5) + P("M80 128H300L326 194H54Z", "", "#ffffff", 2, ' opacity=".8"');
      if (busy) { out += R(30, 205, 320, 7, "#7dd3fc", 3, "", 0, ' class="scan-glow"'); }
    }
    out += P("M28 210H352V232Q352 242 342 242H38Q28 242 28 232Z", "url(#" + p + "body)", "#1e293b", 2.5) + R(48, 220, 66, 10, "#1e293b", 5) + '<circle cx="330" cy="226" r="6" fill="#4ade80" stroke="#14532d" stroke-width="1.5"/>';
    if (s.page === "off") { out += '<g transform="translate(372 92) rotate(5) scale(.95)">' + sheet() + "</g>"; }
    return out;
  }
  function machineWords(s) {
    return "A flatbed scanner. The lid is " + (s.lid ? "open. " : "closed. ") + (s.page === "off" ? "The page is on the desk beside it, printed side up." : "The page is on the glass, printed side down.");
  }
  function result(s, p) {   // the scanning program's picture of the page
    var out = "<defs>" + '<filter id="' + p + 'grey"><feColorMatrix type="saturate" values="0"/></filter></defs>' + R(0, 0, 130, 160, "#cbd5e1", 4);
    if (!s.previewed && !s.scanned) { return out + R(15, 15, 100, 130, "#e2e8f0", 2, "#64748b", 1.5, ' stroke-dasharray="6 5"'); }
    return out + '<g transform="translate(15 15)"' + (s.colour === "grey" ? ' filter="url(#' + p + 'grey)"' : "") + (s.scanned ? "" : ' opacity=".7"') + ">" + sheet() + "</g>" +
      (s.scanned ? "" : R(12, 12, 106, 136, "none", 2, "#1d4ed8", 2.5, ' stroke-dasharray="7 5"'));
  }

  /* ---------- 3. The screen ---------- */

  function draw(box, ui) {
    var v = box.labScan = { p: "scan" + (++uid) + "-", pick: {}, as: null };
    function svg(cls, view) { var n = G.document.createElementNS("http://www.w3.org/2000/svg", "svg"); n.setAttribute("viewBox", view); n.setAttribute("class", cls); n.setAttribute("role", "img"); return n; }
    function group(cls, label, list, seen) {
      var g = ui.el("div", cls);
      g.setAttribute("role", "group"); g.setAttribute("aria-label", label);
      if (seen) { g.appendChild(ui.el("span", "scan-label", label)); }
      list.forEach(function (b) { g.appendChild(b); });
      return g;
    }
    function btn(text, fn) { return ui.button("more-btn", text, fn); }
    function pick(key, text, args) { var b = v.pick[key] = btn(text, function () { ui.act("settings", args); }); return b; }
    function run(name) {   // the light under the lid shows for a moment
      if (!ui.act(name).ok) { return; }
      v.stage.innerHTML = machine(ui.s, v.p, true);
      G.clearTimeout(v.timer);
      v.timer = G.setTimeout(function () { v.stage.innerHTML = machine(ui.s, v.p, false); }, 1500);
    }
    box.appendChild(ui.el("p", "lab-intro", "Your page: " + title(ui.cfg)));
    v.stage = svg("scan-stage", "0 0 480 270");
    box.appendChild(v.stage);
    v.lid = btn("", function () { ui.act("lid", { open: !ui.s.lid }); });
    box.appendChild(group("scan-row scan-row--3", "The scanner", [v.lid,
      btn("Page face down", function () { ui.act("place", { way: "down" }); }), btn("Page face up", function () { ui.act("place", { way: "up" }); })]));

    var app = ui.el("div", "scan-app"), left = ui.el("div", "scan-left"), right = ui.el("div", "scan-right");
    app.appendChild(ui.el("p", "scan-bar", "Scan program"));
    v.pic = svg("scan-pic", "0 0 130 160");
    v.words = ui.el("p", "scan-words");
    left.appendChild(v.pic); left.appendChild(v.words);
    right.appendChild(group("scan-set", "Colour", [pick("colour", "Colour", { colour: "colour" }), pick("grey", "Grey", { colour: "grey" })], true));
    right.appendChild(group("scan-set", "Detail (dpi)", [150, 300, 600].map(function (n) { return pick(n, String(n), { dpi: n }); }), true));
    right.appendChild(group("scan-row", "Scan", [btn("Preview", function () { run("preview"); }), btn("Scan", function () { run("scan"); })]));
    app.appendChild(left); app.appendChild(right);

    var form = ui.el("form", "scan-form"), label = ui.el("label", "", "File name"), save = btn("Save");
    v.name = ui.el("input", "more-input");
    v.name.type = "text"; v.name.maxLength = 60; v.name.autocomplete = "off";
    label.appendChild(v.name);
    save.type = "submit";
    v.types = {};
    var types = ["pdf", "jpg"].map(function (t) { var b = v.types[t] = btn(t.toUpperCase(), function () { v.as = t; types.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); }); }); return b; });
    form.appendChild(label);
    form.appendChild(group("scan-set", "File type", types, true));
    form.appendChild(save);
    form.addEventListener("submit", function (e) { e.preventDefault(); ui.act("save", { name: v.name.value, as: v.as }); });
    app.appendChild(form);
    box.appendChild(app);
  }

  function update(box, ui) {
    var v = box.labScan, s = ui.s, saved = s.saved;
    G.clearTimeout(v.timer);
    v.stage.innerHTML = machine(s, v.p, false);
    v.stage.setAttribute("aria-label", machineWords(s));
    v.pic.innerHTML = result(s, v.p);
    v.pic.setAttribute("aria-label", s.scanned ? "The finished scan of the page." : s.previewed ? "A preview of the page." : "No scan yet.");
    v.words.textContent = saved ? "Saved: " + saved.name + "." + saved.as : s.scanned ? "Scanned" : s.previewed ? "Preview" : "No scan yet";
    v.lid.textContent = s.lid ? "Close the lid" : "Open the lid";
    Object.keys(v.pick).forEach(function (k) { v.pick[k].setAttribute("aria-pressed", k === s.colour || k === String(s.dpi) ? "true" : "false"); });
    if (saved) { v.name.value = saved.name; v.as = saved.as; }
    if (!s.log.length && !s.tried.length) { v.name.value = ""; v.as = null; }
    Object.keys(v.types).forEach(function (t) { v.types[t].setAttribute("aria-pressed", v.as === t ? "true" : "false"); });
  }

  Lab.add("scan", {
    init: function (cfg) { return { lid: false, page: "off", colour: cfg.colour === "grey" ? "grey" : "colour", dpi: DPI[cfg.dpi] ? cfg.dpi : 150, previewed: false, scanned: false, saved: null, done: false }; },
    acts: acts, draw: draw, update: update
  });
}(typeof window !== "undefined" ? window : globalThis));
