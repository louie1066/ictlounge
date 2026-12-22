/* CV Maker, part 1: the drawing (tools/cv-maker.html). No page code here.
   CvDraw.fit(details, options) places the words on A4 pages and returns lists of simple shapes (words, boxes, icons, photo), measured
   in points (595 x 842). The same shapes are drawn three ways, so the preview, the PDF and the picture always match:
   toSvg() for the preview and the layout pictures, toCanvas() for PNG and JPG, and js/cv-files.js for the PDF.
   The twelve layouts are the TEMPLATES list below. A new one needs a line there and, if it has a new heading or header style, a case in
   heading() or header(). js/cv-files.js reads the same settings to build the Word file. */
(function () {
  "use strict";
  var W = 595.28, H = 841.89, BOTTOM = H - 46;
  var me = document.currentScript, FONT_DIR = new URL("vendor/cv-fonts/", me ? me.src : location.href).href;

  // head: how the name is shown. hs: heading style. panel: a coloured strip down one side. split: a second column with no colour.
  // dates: the width of a column on the left for dates. frame: a thin line round the page. stripe: a coloured strip down the left edge.
  // skills: cols (bullets in columns), join (one centred line), chips (rounded boxes). simple: one column, so application websites read it well.
  var TEMPLATES = [
    { id: "simple", name: "Simple", text: "One clear column", simple: true, head: "left", hs: "rule", skills: "cols", photo: "square" },
    { id: "centred", name: "Centred", text: "Formal, name in the middle", simple: true, head: "centre", hs: "centre", skills: "join", photo: "circle" },
    { id: "margin", name: "Side headings", text: "Headings on the left", simple: false, head: "left", hs: "margin", skills: "cols", photo: "square", bar: true },
    { id: "timeline", name: "Timeline", text: "Jobs along a line", simple: true, head: "left", hs: "pill", skills: "cols", photo: "circle", rail: true },
    { id: "skills", name: "Skills first", text: "Good for a first job", simple: true, head: "tint", hs: "bar", skills: "chips", photo: "circle", skillsFirst: true },
    { id: "banner", name: "Banner", text: "Bold band across the top", simple: false, head: "banner", hs: "over", skills: "stack", photo: "square", split: 158 },
    { id: "panel", name: "Light panel", text: "Soft panel on the left", simple: false, head: "left", hs: "block", skills: "stack", photo: "circle", panel: { side: "left", w: 188, dark: false } },
    { id: "dark", name: "Dark panel", text: "Strong panel on the right", simple: false, head: "left", hs: "line", skills: "stack", photo: "circle", panel: { side: "right", w: 188, dark: true } },
    { id: "dates", name: "Dates first", text: "Dates in their own column", simple: false, head: "left", hs: "trail", skills: "cols", photo: "square", dates: 104 },
    { id: "frame", name: "Framed", text: "Thin border, classic look", simple: true, head: "centre", hs: "short", skills: "join", photo: "circle", frame: true },
    { id: "stripe", name: "Side stripe", text: "Colour down the edge", simple: true, head: "left", hs: "plain", skills: "cols", photo: "circle", stripe: 16 },
    { id: "columns", name: "Two columns", text: "Plain, with a side column", simple: false, head: "left", hs: "top", skills: "stack", photo: "square", split: 158 }
  ];
  var SIDE = ["skills", "languages", "certificates", "awards", "interests", "personal"];   // sections that go in the panel or second column
  // Each colour in three shades: lighter, medium, darker. Every shade has a contrast of 4.5 or more with white and with its own pale tint (WCAG AA),
  // so headings, panels and white text on the colour are always readable. Check this before adding a colour.
  var COLOURS = [
    ["Navy", "#3869ad", "#1f3a5f", "#162842"], ["Blue", "#2e5de3", "#1d4ed8", "#13328b"], ["Ocean", "#19718d", "#155e75", "#0e3c4b"],
    ["Teal", "#0f766e", "#0c5c56", "#083d39"], ["Green", "#1a783e", "#166534", "#0e4122"], ["Olive", "#5d7024", "#4d5d1e", "#313c13"],
    ["Gold", "#9a5910", "#854d0e", "#553109"], ["Brown", "#af4a17", "#8a3a12", "#5a260c"], ["Red", "#b91c1c", "#a21919", "#6d1111"],
    ["Burgundy", "#c52854", "#8a1c3b", "#5d1328"], ["Pink", "#be185d", "#9f144e", "#6b0e35"], ["Plum", "#b121bc", "#86198f", "#591160"],
    ["Purple", "#8045dd", "#5b21b6", "#3e167b"], ["Charcoal", "#596a83", "#374151", "#262c37"], ["Grey", "#686868", "#595959", "#393939"],
    ["Black", "#404040", "#262626", "#000000"]
  ];
  // k evens out the fonts, because the same size looks bigger in some fonts than in others. word: the matching font in Word.
  var FONTS = {
    clean: { family: "CV Clean", word: "Calibri", back: "Calibri, sans-serif", k: 1.05 },
    plain: { family: "CV Plain", word: "Arial", back: "Arial, sans-serif", k: 0.95 },
    serif: { family: "CV Serif", word: "Times New Roman", back: "'Times New Roman', serif", k: 1.04 }
  };
  var INK = "#1f2937", SOFT = "#4b5563", LINE = "#cbd5e1";

  // Our own plain icons, 24 x 24, lines only. No company logos (they are trademarks).
  var ICONS = {
    email: "M3 5.5H21V18.5H3ZM3 6.5L12 13L21 6.5",
    phone: "M5 3.5H9L11 8.5L8.5 10.5C9.5 12.8 11.2 14.5 13.5 15.5L15.5 13L20.5 15V19C20.5 20 19.7 20.7 18.7 20.6C10.6 20 4 13.4 3.4 5.3C3.3 4.3 4 3.5 5 3.5Z",
    place: "M12 21.5C8 17 5 13.4 5 9.8C5 5.9 8.1 3 12 3C15.9 3 19 5.9 19 9.8C19 13.4 16 17 12 21.5ZM12 7.3L14.5 9.8L12 12.3L9.5 9.8Z",
    web: "M12 3C17 3 21 7 21 12C21 17 17 21 12 21C7 21 3 17 3 12C3 7 7 3 12 3ZM3 12H21M12 3C9 6 8 9 8 12C8 15 9 18 12 21M12 3C15 6 16 9 16 12C16 15 15 18 12 21",
    person: "M3 4H21V20H3ZM9 7.5L11.5 10L9 12.5L6.5 10ZM5.8 17C5.8 13.8 12.2 13.8 12.2 17M15 9H18.5M15 13H18.5",
    code: "M8 6L2.5 12L8 18M16 6L21.5 12L16 18M13.5 4.5L10.5 19.5",
    picture: "M3 4.5H21V19.5H3ZM3 16.5L8.5 11L13 15.5L16 12.5L21 17M16 7.5L17.3 8.8L16 10.1L14.7 8.8Z",
    chat: "M3 4.5H21V16.5H11L6.5 20.5V16.5H3ZM7.5 9H16.5M7.5 12.5H13",
    play: "M3 5H21V19H3ZM10 9L15.5 12L10 15Z",
    link: "M10 14L14 10M11 7L13.5 4.5C16.5 1.5 22 6.5 19 10L16.5 12.5M13 17L10.5 19.5C7.5 22.5 2 17.5 5 14L7.5 11.5"
  };
  var LINKS = { "LinkedIn": "person", "Website": "web", "Portfolio": "picture", "GitHub": "code", "Instagram": "picture", "Facebook": "person", "X": "chat", "YouTube": "play", "Other": "link" };

  // ---------- small helpers ----------
  function rgb(hex) { return [1, 3, 5].map(function (i) { return parseInt(hex.slice(i, i + 2), 16); }); }
  function mix(a, b, t) {   // t = how much of b
    var x = rgb(a), y = rgb(b);
    return "#" + x.map(function (v, i) { return ("0" + Math.round(v + (y[i] - v) * t).toString(16)).slice(-2); }).join("");
  }
  function clean(s) { return String(s || "").replace(/[\u0000-\u0008\u000b-\u001f\u007f]/g, "").replace(/[ \t\u00a0]+/g, " ").trim(); }
  function lines(s) { return String(s || "").split(/\r?\n/).map(function (x) { return clean(x).replace(/^[-*\u2022\u25cf\u00b7]\s+/, ""); }).filter(Boolean); }
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }

  // ---------- fonts ----------
  var loaded = {};   // name: promise of [regular bytes, bold bytes]
  function loadFont(name) {
    if (!loaded[name]) {
      loaded[name] = Promise.all(["regular", "bold"].map(function (w) {
        return fetch(FONT_DIR + name + "-" + w + ".ttf").then(function (r) { if (!r.ok) { throw new Error("font"); } return r.arrayBuffer(); }).then(function (buf) {
          var face = new FontFace(FONTS[name].family, buf.slice(0), { weight: w === "bold" ? "700" : "400" });
          return face.load().then(function () { document.fonts.add(face); cache = {}; return buf; });
        });
      }));
      loaded[name].catch(function () { loaded[name] = null; });
    }
    return loaded[name];
  }
  var pen = document.createElement("canvas").getContext("2d"), cache = {};
  function css(font, size, bold) { return (bold ? "700 " : "400 ") + size + "px '" + FONTS[font].family + "', " + FONTS[font].back; }
  function width(font, s, size, bold) {
    var key = font + (bold ? 1 : 0) + s;
    if (cache[key] === undefined) { pen.font = css(font, 100, bold); cache[key] = pen.measureText(s).width / 100; }
    return cache[key] * size;
  }

  // Optional personal details, expected in some countries only. Each one that is filled in is a line in the "Personal details" section.
  var PERSONAL = [["born", "Date of birth"], ["nationality", "Nationality"], ["marital", "Marital status"], ["gender", "Gender"], ["permit", "Work permit or visa"], ["driving", "Driving licence"]];

  // ---------- the details as a list of sections ----------
  function contacts(d) {
    var out = [];
    if (clean(d.email)) { out.push({ icon: "email", label: "Email", text: clean(d.email), href: "mailto:" + clean(d.email) }); }
    if (clean(d.phone)) { out.push({ icon: "phone", label: "Phone", text: clean(d.phone), href: "tel:" + clean(d.phone).replace(/[^\d+]/g, "") }); }
    if (clean(d.place)) { out.push({ icon: "place", label: "Location", text: clean(d.place) }); }
    (d.links || []).forEach(function (l) {
      var t = clean(l.url); if (!t) { return; }
      var bare = t.replace(/^https?:\/\/(www\.)?/i, "").replace(/\/$/, ""), isWeb = /^[^\s@]+\.[^\s@]{2,}/.test(bare);
      out.push({ icon: LINKS[l.kind] || "link", label: l.kind === "Other" ? "Link" : l.kind, text: isWeb ? bare : (l.kind === "Other" ? t : l.kind + ": " + t),
        bare: isWeb ? bare : t, href: isWeb ? "https://" + t.replace(/^https?:\/\//i, "") : "" });
    });
    return out;
  }
  function entries(list) {
    return (list || []).map(function (e) {
      var from = clean(e.from), to = e.now ? "Present" : clean(e.to);
      return { title: clean(e.title), org: [clean(e.org), clean(e.place)].filter(Boolean).join(", "), dates: [from, to].filter(Boolean).join(" \u2013 "), points: lines(e.points) };
    }).filter(function (e) { return e.title || e.org || e.points.length; });
  }
  function sections(d, o, tpl) {
    var s = {}, order;
    function para(key, title, text) { var p = lines(text); if (p.length) { s[key] = { key: key, title: title, type: "para", paras: p }; } }
    function ent(key, title, list) { var e = entries(list); if (e.length) { s[key] = { key: key, title: title, type: "entries", entries: e }; } }
    function list(key, title, items) { if (items.length) { s[key] = { key: key, title: title, type: "list", items: items }; } }
    para("profile", "Profile", d.profile);
    ent("jobs", "Work experience", d.jobs); ent("schools", "Education", d.schools);
    ent("projects", "Projects", d.projects); ent("volunteer", "Volunteering", d.volunteer);
    list("skills", "Skills", lines(String(d.skills || "").replace(/[,;]/g, "\n")));
    list("languages", "Languages", lines(d.languages)); list("certificates", "Certificates", lines(d.certificates)); list("awards", "Awards", lines(d.awards));
    list("personal", "Personal details", PERSONAL.filter(function (p) { return clean(d[p[0]]); }).map(function (p) { return p[1] + ": " + clean(d[p[0]]); }));
    para("interests", "Interests", d.interests); para("references", "References", d.references);
    order = o.first === "education" ? ["schools", "projects", "jobs", "volunteer"] : ["jobs", "schools", "projects", "volunteer"];
    order = ["profile"].concat(tpl.skillsFirst ? ["skills"] : [], order, ["skills", "certificates", "languages", "awards", "interests", "personal", "references"]);
    return order.filter(function (k, i) { return s[k] && order.indexOf(k) === i; }).map(function (k) { return s[k]; });
  }

  // ---------- placing words on pages ----------
  function layout(d, o, scale, tight) {   // tight: how much of the normal gaps to keep
    var tpl = TEMPLATES.filter(function (t) { return t.id === o.template; })[0] || TEMPLATES[0];
    var col = o.colour, tint = mix(col, "#ffffff", 0.9), pages = [], font = o.font, info = {};
    var dark = mix(col, "#000000", 0.12);
    function fs(n) { return Math.round(n * scale * FONTS[font].k * 2) / 2; }   // half points, as Word uses
    function sp(n) { return n * scale * tight; }
    var IN = 12 * scale;   // how far bullet text is indented (not squeezed with the gaps)
    var BODY = fs(10.5), LH = BODY * 1.32;
    function wid(s, size, bold) { return width(font, s, size, bold); }
    function page(i) {
      while (pages.length <= i) {
        var p = { bg: [], fg: [] }; pages.push(p);
        if (tpl.panel) { p.bg.push({ t: "rect", x: tpl.panel.side === "left" ? 0 : W - tpl.panel.w, y: 0, w: tpl.panel.w, h: H, fill: tpl.panel.dark ? dark : tint }); }
        if (tpl.stripe) { p.bg.push({ t: "rect", x: 0, y: 0, w: tpl.stripe, h: H, fill: col }); }
        if (tpl.frame) { [[16, 16, W - 32, 1.2], [16, H - 17.2, W - 32, 1.2], [16, 16, 1.2, H - 32], [W - 17.2, 16, 1.2, H - 32]].forEach(function (b) { p.bg.push({ t: "rect", x: b[0], y: b[1], w: b[2], h: b[3], fill: col }); }); }
        if (tpl.bar) { p.bg.push({ t: "rect", x: 0, y: 0, w: W, h: 9, fill: col }); }
      }
      return pages[i];
    }
    page(0);

    // Splits text into lines that fit. Long web addresses break anywhere; Chinese, Japanese and Korean break between characters.
    function wrap(text, w, size, bold) {
      var bits = text.match(/[\u2e80-\u9fff\uac00-\ud7af\uf900-\ufaff\uff00-\uffef]|[^\s\u2e80-\u9fff\uac00-\ud7af\uf900-\ufaff\uff00-\uffef]+|\s+/g) || [], out = [], line = "";
      bits.forEach(function (b) {
        if (/^\s+$/.test(b)) { if (line) { line += " "; } return; }
        if (wid(line + b, size, bold) <= w) { line += b; return; }
        if (line.trim()) { out.push(line.trim()); line = ""; }
        while (wid(b, size, bold) > w && b.length > 1) {
          var chars = Array.from(b), n = chars.length - 1;
          while (n > 1 && wid(chars.slice(0, n).join(""), size, bold) > w) { n--; }
          var soft = chars.slice(0, n).join("").search(/[\/@._-][^\/@._-]*$/);   // break after a / @ . _ or - if there is one
          if (soft > 2) { n = Array.from(b.slice(0, soft + 1)).length; }
          out.push(chars.slice(0, n).join("")); b = chars.slice(n).join("");
        }
        line = b;
      });
      if (line.trim()) { out.push(line.trim()); }
      return out;
    }

    // A column that text flows down, moving to the next page when it is full.
    function Col(x, w, top, next, ink) { this.x = x; this.w = w; this.y = top; this.p = 0; this.next = next; this.ink = ink || {}; }
    Col.prototype = {
      add: function (shape) { page(this.p).fg.push(shape); },
      turn: function () { this.p++; page(this.p); this.y = this.next; },
      need: function (h) { if (this.y + h > BOTTOM && this.y > this.next + 1) { this.turn(); } },
      gap: function (h) { if (this.y > this.next + 1 || this.p === 0) { this.y += h; } },
      text: function (s, st) {
        st = st || {};
        var size = st.size || BODY, lh = st.lh || size * 1.32, x = this.x + (st.in || 0), w = (st.w || this.w) - (st.in || 0), self = this;
        wrap(s, w, size, st.bold).forEach(function (l, i) {
          self.need(lh);
          var at = x, lw = st.align ? wid(l, size, st.bold) : 0;
          if (st.align === "centre") { at = x + (w - lw) / 2; } else if (st.align === "right") { at = x + w - lw; }
          var y = self.y + lh / 2 + size * 0.33;
          if (!i && st.bullet) { self.add({ t: "text", x: x - IN * 0.83, y: y, s: "\u2022", size: size, color: st.dot || self.ink.accent || col }); }
          self.add({ t: "text", x: at, y: y, s: l, size: size, bold: st.bold, color: st.color || self.ink.main || INK, href: st.href });
          self.y += lh;
        });
      }
    };
    function high(text, w, size, bold) { return wrap(text, w, size, bold).length * size * 1.32; }

    // ---------- headings ----------
    function heading(c, title, keep) {
      var style = c.ink.head || tpl.hs, size = fs(12.5), lh = size * 1.32, y;
      c.gap(sp(style === "margin" ? 9 : 13)); c.need(lh + sp(8) + keep);
      y = c.y;
      if (style === "rule") {
        c.text(title.toUpperCase(), { size: size, bold: true, color: col });
        c.add({ t: "rect", x: c.x, y: c.y + sp(1), w: c.w, h: 0.9, fill: col }); c.y += sp(6);
      } else if (style === "centre") {
        var tw = wid(title.toUpperCase(), size, true), side = (c.w - tw) / 2 - 12;
        c.text(title.toUpperCase(), { size: size, bold: true, color: col, align: "centre" });
        if (side > 10) {
          c.add({ t: "rect", x: c.x, y: y + lh / 2, w: side, h: 0.8, fill: col });
          c.add({ t: "rect", x: c.x + c.w - side, y: y + lh / 2, w: side, h: 0.8, fill: col });
        }
        c.y += sp(4);
      } else if (style === "pill") {
        c.add({ t: "rect", x: c.x, y: y, w: wid(title, size, true) + 20, h: lh + sp(3), r: (lh + sp(3)) / 2, fill: col });
        c.y += sp(1.5); c.text(title, { size: size, bold: true, color: "#ffffff", in: 10 }); c.y += sp(7);
      } else if (style === "bar") {
        c.add({ t: "rect", x: c.x, y: y + sp(1), w: 4, h: lh - sp(2), fill: col });
        c.text(title, { size: fs(13.5), lh: lh, bold: true, color: col, in: 12 }); c.y += sp(4);
      } else if (style === "over") {
        c.add({ t: "rect", x: c.x, y: y, w: 30, h: 2.6, fill: col }); c.y += sp(6);
        c.text(title, { size: fs(13.5), bold: true, color: col }); c.y += sp(3);
      } else if (style === "block") {
        c.add({ t: "rect", x: c.x, y: y + lh / 2 - 3.5, w: 7, h: 7, fill: col });
        c.text(title, { size: size, bold: true, color: col, in: 14 }); c.y += sp(4);
      } else if (style === "margin") {
        c.add({ t: "rect", x: c.x - 126, y: y, w: c.w + 126, h: 0.7, fill: LINE }); c.y += sp(9);
        var m = new Col(c.x - 126, 112, c.y, c.next); m.p = c.p; m.text(title, { size: size, bold: true, color: col, lh: LH });
        c.floor = m.y;
      } else if (style === "trail") {   // the line carries on from the end of the words
        c.text(title, { size: fs(13.5), lh: lh, bold: true, color: col }); var tx = wid(title, fs(13.5), true) + 10;
        c.add({ t: "rect", x: c.x + tx, y: y + lh / 2, w: Math.max(0, c.w - tx), h: 1, fill: mix(col, "#ffffff", 0.55) }); c.y += sp(4);
      } else if (style === "short") {
        c.text(title, { size: fs(14), bold: true, color: col, align: "centre" });
        c.add({ t: "rect", x: c.x + c.w / 2 - 20, y: c.y + sp(1), w: 40, h: 1.4, fill: col }); c.y += sp(7);
      } else if (style === "plain") {
        c.text(title, { size: fs(15), bold: true, color: col }); c.y += sp(3);
      } else if (style === "top") {
        c.add({ t: "rect", x: c.x, y: y, w: c.w, h: 1, fill: col }); c.y += sp(5);
        c.text(title.toUpperCase(), { size: fs(11.5), bold: true, color: col }); c.y += sp(4);
      } else {   // line: a plain heading with a thin line under it
        c.text(title, { size: fs(13.5), bold: true, color: c.ink.accent || col });
        c.add({ t: "rect", x: c.x, y: c.y + sp(1), w: c.w, h: 0.7, fill: c.ink.rule || LINE }); c.y += sp(6);
      }
    }

    // ---------- sections ----------
    function entry(c, e, last, narrow) {
      var x0 = c.x, w0 = c.w, bold = fs(11.5), tl = bold * 1.32;
      if (tpl.rail) { c.x += 18; c.w -= 18; }
      if (tpl.dates) { c.x += tpl.dates; c.w -= tpl.dates; }
      var dw = e.dates && !narrow && !tpl.dates ? wid(e.dates, BODY) + 12 : 0, top = e.title || e.org, sub = e.title ? e.org : "";
      if (narrow && e.dates) { sub = sub ? sub + "  |  " + e.dates : e.dates; }
      var head = high(top, c.w - dw, bold, true) + (sub ? high(sub, c.w, BODY) : 0);
      c.need(head + (e.points[0] ? Math.min(3, wrap(e.points[0], c.w - IN, BODY).length) * LH : 0));
      var p0 = c.p, y0 = c.y + tl / 2;
      if (dw) { c.add({ t: "text", x: c.x + c.w - dw + 12, y: c.y + tl / 2 + BODY * 0.33, s: e.dates, size: BODY, color: SOFT }); }
      var when = null;
      if (tpl.dates && e.dates) { when = new Col(x0, tpl.dates - 14, c.y, c.next); when.p = c.p; when.text(e.dates, { lh: tl, color: SOFT }); }
      if (top) { c.text(top, { size: bold, bold: true, w: c.w - dw }); } else { c.y += tl; }
      if (sub) { c.text(sub, { color: c.ink.soft || SOFT }); }
      if (e.points.length) { c.y += sp(1.5); }
      var tall = e.points.map(function (b) { return high(b, c.w - IN, BODY) + sp(1); }), n = tall.length;
      e.points.forEach(function (b, i) {
        if (n > 2 && i === n - 2) { c.need(tall[i] + tall[i + 1]); }   // no single bullet left alone at the top of a page
        c.text(b, { in: IN, bullet: true, w: c.w }); c.y += sp(1);
      });
      if (when && when.p === c.p && when.y > c.y) { c.y = when.y; }
      if (!last) { c.gap(sp(6)); }
      if (tpl.dates) { c.x = x0; c.w = w0; }
      if (tpl.rail) {
        c.x = x0; c.w = w0;
        page(p0).bg.push({ t: "circle", cx: x0 + 5, cy: y0, r: 4, fill: "#ffffff", stroke: col, sw: 2 });
        for (var p = p0; p <= c.p; p++) {
          var a = p === p0 ? y0 + 6.5 : c.next, z = p === c.p ? c.y - sp(last ? 2 : 1) : BOTTOM;
          if (z > a) { page(p).bg.push({ t: "rect", x: x0 + 4.3, y: a, w: 1.4, h: z - a, fill: mix(col, "#ffffff", 0.6) }); }
        }
      }
    }
    function list(c, items, style) {
      var i, x;
      if (style === "join") { c.text(items.join("  \u2022  "), { align: "centre" }); return; }
      if (style === "chips") {
        var h = LH + sp(4); x = c.x; c.need(h);
        items.forEach(function (s) {
          var w = Math.min(c.w, wid(s, BODY) + 18), ls = wrap(s, c.w - 18, BODY);
          if (x > c.x && x + w > c.x + c.w) { x = c.x; c.y += h + sp(5); c.need(h); }
          if (ls.length > 1) { c.text(s, {}); c.y -= h; x = c.x + c.w; return; }
          c.add({ t: "rect", x: x, y: c.y, w: w, h: h, r: h / 2, fill: tint });
          c.add({ t: "text", x: x + 9, y: c.y + h / 2 + BODY * 0.33, s: s, size: BODY, color: INK });
          x += w + 6;
        });
        c.y += h; return;
      }
      var n = 1;
      if (style === "cols") {
        var most = Math.max.apply(null, items.map(function (s) { return wid(s, BODY); })) + IN + 10;
        n = Math.max(1, Math.min(3, Math.floor(c.w / most), items.length));
      }
      var cw = c.w / n;
      for (i = 0; i < items.length; i += n) {
        var row = items.slice(i, i + n), tall = Math.max.apply(null, row.map(function (s) { return high(s, cw - IN - (n > 1 ? 6 : 0), BODY); }));
        c.need(tall); var y = c.y;
        row.forEach(function (s, k) { c.y = y; var keepX = c.x; c.x += k * cw; c.text(s, { in: IN, bullet: true, w: cw - (n > 1 ? 6 : 0) }); c.x = keepX; });
        c.y = y + tall + sp(1.2);
      }
    }
    function section(c, s, narrow) {
      heading(c, s.title, s.type === "entries" ? fs(11.5) * 1.32 + LH * 3 : LH * Math.min(2, s.type === "para" ? high(s.paras[0], c.w, BODY) / LH : s.items.length));
      if (s.type === "para") { s.paras.forEach(function (p, i) { if (i) { c.y += sp(3); } c.text(p, { align: tpl.head === "centre" && s.key !== "profile" && s.key !== "references" ? "centre" : "" }); }); }
      else if (s.type === "entries") { s.entries.forEach(function (e, i) { entry(c, e, i === s.entries.length - 1, narrow); }); }
      else { list(c, s.items, (s.key === "skills" || s.key === "languages" || (s.key === "personal" && tpl.skills !== "chips")) ? (narrow || c.ink.stack ? "stack" : tpl.skills) : (tpl.skills === "join" ? "join" : "stack")); }
      if (c.floor && c.floor > c.y) { c.y = c.floor; }
      c.floor = 0;
    }

    // ---------- contact details ----------
    function contactRow(c, items, align, ink) {
      var size = fs(10), lh = size * 1.55, ic = o.icons ? size + 4.5 : 0, gap = 15, rows = [[]], x = 0;
      items.forEach(function (it) {
        var w = Math.min(c.w, wid(it.text, size) + ic);
        if (x && x + gap + w > c.w) { rows.push([]); x = 0; }
        rows[rows.length - 1].push({ it: it, w: w }); x += (x ? gap : 0) + w;
      });
      info.rows = rows.map(function (row) { return row.map(function (r) { return r.it; }); });   // the Word file uses the same lines
      rows.forEach(function (row) {
        if (!row.length) { return; }
        var total = row.reduce(function (a, r) { return a + r.w; }, 0) + gap * (row.length - 1), at = align === "centre" ? c.x + (c.w - total) / 2 : c.x;
        row.forEach(function (r, i) {
          var y = c.y + lh / 2;
          if (i && !o.icons) { c.add({ t: "rect", x: at - gap / 2 - 0.4, y: y - size * 0.42, w: 0.8, h: size * 0.84, fill: ink.rule || "#94a3b8" }); }
          if (ic) { c.add({ t: "icon", name: r.it.icon, x: at, y: y - size / 2 - 0.3, size: size + 1, color: ink.accent || col }); }
          var fit = size; while (fit > 6 && wid(r.it.text, fit) > c.w - ic) { fit -= 0.5; }   // one very long address
          c.add({ t: "text", x: at + ic, y: y + size * 0.33, s: r.it.text, size: fit, color: ink.main || INK, href: r.it.href });
          at += r.w + gap;
        });
        c.y += lh;
      });
    }
    function contactStack(c, items) {
      var size = fs(10), lh = size * 1.32, ic = o.icons ? size + 7 : 0;
      items.forEach(function (it) {
        var y = c.y;
        if (ic) { c.add({ t: "icon", name: it.icon, x: c.x, y: y + lh / 2 - size / 2 - 0.5, size: size + 1.5, color: c.ink.accent || col }); }
        var small = size; while (small > size * 0.86 && wid(it.text, small) > c.w - ic) { small -= 0.25; }   // a little smaller, if that keeps it on one line
        if (wid(it.text, small) > c.w - ic) { small = size; }
        c.text(it.text, { size: small, lh: lh, in: ic, href: it.href }); c.y += sp(4.5);
      });
    }
    function nameText(c, align, colour, w) {   // a long name gets smaller before it wraps
      var name = clean(d.name) || "Your name", size = fs(28);
      while (size > fs(19) && wid(name, size, true) > w) { size -= 0.5; }
      c.text(name, { size: size, lh: size * 1.16, bold: true, color: colour, align: align, w: w }); info.name = size;
    }

    // ---------- the page ----------
    var all = sections(d, o, tpl), con = contacts(d), role = clean(d.role), pic = o.photo && o.photo[tpl.photo], M = 46, c, side;
    function put(c, x, y, s) { c.add({ t: "img", x: x, y: y, w: s, h: s, src: pic, round: tpl.photo === "circle" }); }
    var PH = sp(88);
    if (tpl.panel) {
      var left = tpl.panel.side === "left", pw = tpl.panel.w, px = left ? 0 : W - pw, light = { main: "#ffffff", soft: "#e5e7eb", accent: "#ffffff", rule: mix(dark, "#ffffff", 0.45), head: "line", stack: true };
      side = new Col(px + 22, pw - 40, 42, 42, tpl.panel.dark ? light : { stack: true, head: "line", rule: mix(col, "#ffffff", 0.55) });
      c = new Col(left ? pw + 26 : 40, W - pw - 26 - 40, 40, 44);
      nameText(c, "", col, c.w);
      if (role) { c.text(role, { size: fs(14), color: SOFT }); }
      c.y += sp(4);
      if (pic) { var big = Math.min(pw - 60, 118); put(side, px + (pw - big) / 2, side.y, big); side.y += big + sp(8); info.pic = big; }
      if (con.length) { if (!pic) { side.y -= sp(13); } heading(side, "Contact", LH); contactStack(side, con); } else if (!pic) { side.y -= sp(13); }
      all.forEach(function (s) { section(SIDE.indexOf(s.key) >= 0 ? side : c, s, SIDE.indexOf(s.key) < 0); });
    } else if (tpl.head === "banner") {
      c = new Col(M, W - 2 * M, 30, 46);
      var bw = c.w - (pic ? PH + 20 : 0), band = { main: "#ffffff", accent: "#ffffff", rule: mix(col, "#ffffff", 0.6) }, full = c.w;
      if (pic) { put(c, M + c.w - PH, 28, PH); info.pic = PH; }
      c.w = bw; nameText(c, "", "#ffffff", bw);
      if (role) { c.text(role, { size: fs(14), color: "#ffffff" }); }
      c.y += sp(6); contactRow(c, con, "", band); c.w = full;
      info.band = Math.max(c.y + 18, pic ? PH + 56 : 0);
      page(0).bg.push({ t: "rect", x: 0, y: 0, w: W, h: info.band, fill: col });
      side = new Col(W - M - tpl.split, tpl.split, info.band + sp(6), 40, { stack: true });
      c.w = W - 2 * M - tpl.split - 30; c.y = info.band + sp(6);
      all.forEach(function (s) { section(SIDE.indexOf(s.key) >= 0 ? side : c, s, SIDE.indexOf(s.key) < 0); });
      if (side.y > info.band + sp(7) || side.p) { pages.forEach(function (p, i) { p.bg.push({ t: "rect", x: W - M - tpl.split - 15, y: i ? 44 : info.band + sp(20), w: 0.7, h: BOTTOM - (i ? 44 : info.band + sp(20)), fill: LINE }); }); }
    } else {
      c = new Col(M, W - 2 * M, tpl.bar ? 38 : 40, 46);
      var hw = c.w, y0 = c.y;
      if (tpl.head === "centre") {
        if (pic) { put(c, W / 2 - PH / 2, c.y, PH); c.y += PH + sp(6); }
        nameText(c, "centre", col, hw);
        if (role) { c.text(role, { size: fs(14), color: SOFT, align: "centre" }); }
        c.y += sp(4); contactRow(c, con, "centre", {});
      } else {
        var boxed = tpl.head === "tint", inn = boxed ? 16 : 0;
        if (boxed) { c.y -= 8; y0 = c.y; c.y += 13; c.x += inn; }
        if (pic) { hw -= PH + 18; put(c, W - M - inn - PH, y0 + (boxed ? 13 : 0), PH); }
        c.w = hw - 2 * inn; nameText(c, "", tpl.id === "timeline" ? INK : col, c.w);
        if (role) { c.text(role, { size: fs(14), color: tpl.id === "timeline" ? col : SOFT }); }
        if (!tpl.split) { c.y += sp(4); contactRow(c, con, "", {}); }
        c.x = M; c.w = W - 2 * M;
        if (pic) { c.y = Math.max(c.y, y0 + PH + (boxed ? 13 : 0)); }
        if (boxed) { c.y += 11; page(0).bg.push({ t: "rect", x: M, y: y0, w: c.w, h: c.y - y0, r: 8, fill: tint }); }
      }
      info.pic = pic ? PH : 0;
      if (tpl.hs === "margin") { c.x += 126; c.w -= 126; c.y += sp(4); }
      if (tpl.split) {   // Two columns: contact details and short lists on the left, the rest on the right
        var y1 = c.y + sp(4), skip = tpl.split + 30, x1 = M + tpl.split + 15;
        side = new Col(M, tpl.split, y1, 46, { stack: true }); c.x = M + skip; c.w = W - 2 * M - skip; c.y = y1; info.split = y1;
        if (con.length) { heading(side, "Contact", LH); contactStack(side, con); }
        all.forEach(function (s) { section(SIDE.indexOf(s.key) >= 0 ? side : c, s, SIDE.indexOf(s.key) < 0); });
        pages.forEach(function (p, i) { p.bg.push({ t: "rect", x: x1, y: i ? 44 : y1 + sp(13), w: 0.7, h: BOTTOM - (i ? 44 : y1 + sp(13)), fill: LINE }); });
      } else { all.forEach(function (s) { section(c, s); }); }
    }
    var end = pages.length === 1 ? 0 : 1;   // 2 pages or more: a small line at the foot with the name and page number
    if (end) {
      var fx = tpl.panel ? c.x : M, fw = tpl.panel ? c.w : W - 2 * M;
      pages.forEach(function (p, i) {
        var s = (clean(d.name) ? clean(d.name) + "  |  " : "") + "Page " + (i + 1) + " of " + pages.length;
        p.fg.push({ t: "text", x: fx + fw - wid(s, 8.5), y: H - 24, s: s, size: 8.5, color: SOFT, foot: true });
      });
    }
    var lastY = Math.max(c.p === pages.length - 1 ? c.y : 0, side && side.p === pages.length - 1 ? side.y : 0);
    info.fs = fs; info.scale = scale; info.tight = tight; info.tpl = tpl; info.tint = tint; info.dark = dark;
    return { pages: pages, full: lastY / BOTTOM, info: info };
  }

  // Tries the normal text size first, then slightly smaller text and gaps (about 11 down to 10 points in the Clean font) until the CV fits the pages chosen.
  // If it still does not fit, nothing is cut: every page is returned, at the normal size.
  function fit(d, o) {
    var tries = [[1, 1], [0.97, 0.92], [0.94, 0.84], [0.91, 0.72]], i, r, first;
    for (i = 0; i < tries.length; i++) {
      r = layout(d, o, tries[i][0], tries[i][1]); if (!i) { first = r; }
      if (r.pages.length <= o.pages) { r.fits = true; return r; }
    }
    first.fits = false; return first;
  }

  // ---------- drawing the shapes ----------
  function roundPath(s) {
    var r = Math.min(s.r, s.w / 2, s.h / 2), k = r * 0.5523, x = s.x, y = s.y, X = x + s.w, Y = y + s.h;
    function n(v) { return Math.round(v * 100) / 100; }
    return "M" + n(x + r) + " " + n(y) + "L" + n(X - r) + " " + n(y) + "C" + [X - r + k, y, X, y + r - k, X, y + r].map(n).join(" ") + "L" + n(X) + " " + n(Y - r) +
      "C" + [X, Y - r + k, X - r + k, Y, X - r, Y].map(n).join(" ") + "L" + n(x + r) + " " + n(Y) + "C" + [x + r - k, Y, x, Y - r + k, x, Y - r].map(n).join(" ") + "L" + n(x) + " " + n(y + r) +
      "C" + [x, y + r - k, x + r - k, y, x + r, y].map(n).join(" ") + "Z";
  }
  function toSvg(p, font, label) {
    function n(v) { return Math.round(v * 100) / 100; }
    var fam = "'" + FONTS[font].family + "'," + FONTS[font].back;
    var out = p.bg.concat(p.fg).map(function (s) {
      if (s.t === "text") { return '<text x="' + n(s.x) + '" y="' + n(s.y) + '" font-size="' + s.size + '"' + (s.bold ? ' font-weight="700"' : "") + ' fill="' + s.color + '">' + esc(s.s.replace(/ {2}/g, "\u00a0 ")) + "</text>"; }
      if (s.t === "rect") { return s.r ? '<path d="' + roundPath(s) + '" fill="' + s.fill + '"/>' : '<rect x="' + n(s.x) + '" y="' + n(s.y) + '" width="' + n(s.w) + '" height="' + n(s.h) + '" fill="' + s.fill + '"/>'; }
      if (s.t === "circle") { return '<circle cx="' + n(s.cx) + '" cy="' + n(s.cy) + '" r="' + s.r + '" fill="' + s.fill + '" stroke="' + s.stroke + '" stroke-width="' + s.sw + '"/>'; }
      if (s.t === "icon") { return '<path d="' + ICONS[s.name] + '" transform="translate(' + n(s.x) + " " + n(s.y) + ") scale(" + n(s.size / 24 * 1000) / 1000 + ')" fill="none" stroke="' + s.color + '" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>'; }
      return '<image x="' + n(s.x) + '" y="' + n(s.y) + '" width="' + n(s.w) + '" height="' + n(s.h) + '" href="' + esc(s.src) + '"/>';
    }).join("");
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + W + " " + H + '" ' + (label ? 'role="img" aria-label="' + esc(label) + '"' : 'aria-hidden="true" focusable="false"') +
      ' font-family="' + esc(fam) + '" style="white-space:pre"><rect width="' + W + '" height="' + H + '" fill="#fff"/>' + out + "</svg>";
  }
  function loadImage(src) {
    return new Promise(function (ok, no) { var im = new Image(); im.onload = function () { ok(im); }; im.onerror = function () { no(new Error("picture")); }; im.src = src; });
  }
  async function toCanvas(p, font, k) {
    var cv = document.createElement("canvas"); cv.width = Math.round(W * k); cv.height = Math.round(H * k);
    var g = cv.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, cv.width, cv.height); g.scale(k, k);
    var all = p.bg.concat(p.fg);
    for (var i = 0; i < all.length; i++) {
      var s = all[i];
      if (s.t === "text") { g.font = css(font, s.size, s.bold); g.fillStyle = s.color; g.fillText(s.s, s.x, s.y); }
      else if (s.t === "rect") { g.fillStyle = s.fill; if (s.r) { g.fill(new Path2D(roundPath(s))); } else { g.fillRect(s.x, s.y, s.w, s.h); } }
      else if (s.t === "circle") { g.beginPath(); g.arc(s.cx, s.cy, s.r, 0, 7); g.fillStyle = s.fill; g.fill(); g.strokeStyle = s.stroke; g.lineWidth = s.sw; g.stroke(); }
      else if (s.t === "icon") { g.save(); g.translate(s.x, s.y); g.scale(s.size / 24, s.size / 24); g.strokeStyle = s.color; g.lineWidth = 2; g.lineJoin = g.lineCap = "round"; g.stroke(new Path2D(ICONS[s.name])); g.restore(); }
      else { g.drawImage(await loadImage(s.src), s.x, s.y, s.w, s.h); }
    }
    return cv;
  }

  // ---------- an invented person, for the layout pictures and "Fill in an example" ----------
  var SAMPLE = {
    name: "Maya Fernandes", role: "IT Support Technician", email: "maya.fernandes@example.com", phone: "01632 960 147", place: "Leeds, UK",
    links: [{ kind: "LinkedIn", url: "linkedin.com/in/maya-example" }, { kind: "Website", url: "maya.example.com" }],
    profile: "Friendly IT support technician with four years of experience helping staff and students. I explain technical problems in plain words and fix most of them on the first call. I am looking for a second-line support role in a school or college.",
    jobs: [
      { title: "IT Support Technician", org: "Northfield College", place: "Leeds", from: "Sep 2023", to: "", now: true, points: "Look after 420 laptops and desktops across two sites\nCut the average repair time from three days to one by keeping spare parts in stock\nWrote 25 short help guides, which reduced repeat calls by 30%\nTrain new staff to use Microsoft 365 safely" },
      { title: "Helpdesk Assistant", org: "Brightwell Computers", place: "York", from: "Jul 2021", to: "Aug 2023", now: false, points: "Answered about 40 calls and emails a day\nSolved 8 out of 10 problems without passing them on\nSet up laptops, printers and Wi-Fi for small businesses" }
    ],
    schools: [
      { title: "BTEC Level 3 in Information Technology", org: "Riverside Sixth Form", place: "York", from: "2019", to: "2021", now: false, points: "Grade: Distinction, Distinction, Merit" },
      { title: "GCSEs", org: "Hillcrest School", place: "York", from: "2014", to: "2019", now: false, points: "Nine GCSEs including Maths (7), English (6) and Computer Science (8)" }
    ],
    projects: [], volunteer: [{ title: "Code Club Helper", org: "Leeds Community Library", place: "", from: "2022", to: "", now: true, points: "Help children aged 9 to 13 make games in Scratch and Python" }],
    skills: "Windows and macOS\nMicrosoft 365\nNetworking basics\nHardware repair\nPython\nCustomer service\nClear writing",
    languages: "English (first language)\nPortuguese (fluent)", certificates: "CompTIA A+, 2023\nFirst Aid at Work, 2024", awards: "", interests: "Building computers, trail running and photography", references: ""
  };
  var FACE = "data:image/svg+xml," + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><clipPath id="c"><SHAPE/></clipPath></defs><g clip-path="url(#c)"><path fill="#d6e4ee" d="M0 0h100v100H0z"/><path fill="#3b2a24" d="M27 46c-2-24 10-34 23-34s25 10 23 34c-1 12 2 20 5 26H22c3-6 6-14 5-26z"/><path fill="#c98f6b" d="M43 58h14v18H43z"/><ellipse cx="50" cy="44" rx="16" ry="20" fill="#dba27c"/><path fill="#3b2a24" d="M33 42c2-14 10-19 18-19s15 6 16 19c-8-1-15-5-19-11-3 6-8 10-15 11z"/><path fill="#2f5d7c" d="M14 100c1-18 14-26 29-27 3 5 11 5 14 0 15 1 28 9 29 27z"/></g></svg>');
  var FACES = { circle: FACE.replace("%3CSHAPE%2F%3E", encodeURIComponent('<circle cx="50" cy="50" r="50"/>')), square: FACE.replace("%3CSHAPE%2F%3E", encodeURIComponent('<path d="M0 0h100v100H0z"/>')) };

  window.CvDraw = { TEMPLATES: TEMPLATES, SIDE: SIDE, PERSONAL: PERSONAL, COLOURS: COLOURS, FONTS: FONTS, ICONS: ICONS, LINKS: LINKS, SAMPLE: SAMPLE, FACES: FACES, W: W, H: H, INK: INK, SOFT: SOFT, LINE: LINE,
    fit: fit, sections: sections, contacts: contacts, loadFont: loadFont, toSvg: toSvg, toCanvas: toCanvas, roundPath: roundPath, clean: clean, mix: mix, css: css, width: width, loadImage: loadImage };
})();
