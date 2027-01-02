/* Flash Card Builder, part 3: how a card looks, how cards sit on paper, the preview pictures and the PDF (tools/flash-cards.html).
   1. Settings (themes, fonts, paper)   2. Fonts   3. One side of a card   4. Drawing on a canvas   5. Sheets of paper   6. PDF
   A side of a card is first turned into a "scene": a list of words, lines and pictures with exact places, in points. The preview, the PNG
   pictures, the PDF and the PowerPoint file (js/flash-export.js) all draw the same scene, so they always match. */
(function () {
  "use strict";
  const me = document.currentScript, here = (path) => new URL(path, me ? me.src : location.href).href;
  const MM = 72 / 25.4, make = window.FlashMake;

  /* ---------- 1. Settings ---------- */
  // Every theme's text passes 4.5:1 on both sides, and its labels do too. front, back: card colours. ink: text. line: border and labels.
  const THEMES = {
    classic: { name: "Classic", front: "#ffffff", back: "#eaf2ff", ink: "#1b2738", line: "#1d4ed8" },
    mint: { name: "Mint", front: "#e6f7ef", back: "#ffffff", ink: "#12372a", line: "#0b6b4b" },
    sunny: { name: "Sunny", front: "#fff3c4", back: "#fffdf5", ink: "#3b2f0b", line: "#8a4b00" },
    berry: { name: "Berry", front: "#fde8f1", back: "#ffffff", ink: "#471230", line: "#a3125f" },
    lavender: { name: "Lavender", front: "#ece7ff", back: "#fbfaff", ink: "#2a1b57", line: "#5b34c9" },
    night: { name: "Night", front: "#14213d", back: "#22335c", ink: "#ffffff", line: "#ffd166" },
    ink: { name: "Save ink", front: "#ffffff", back: "#ffffff", ink: "#000000", line: "#444444" },
  };
  // word: the matching font in PowerPoint. k evens out the sizes, because some fonts look bigger than others.
  const FONTS = {
    clean: { name: "Clean", word: "Calibri", k: 1.06, files: ["vendor/cv-fonts/clean-regular.ttf", "vendor/cv-fonts/clean-bold.ttf"] },
    plain: { name: "Plain", word: "Arial", k: 0.96, files: ["vendor/cv-fonts/plain-regular.ttf", "vendor/cv-fonts/plain-bold.ttf"] },
    serif: { name: "Book", word: "Times New Roman", k: 1.05, files: ["vendor/cv-fonts/serif-regular.ttf", "vendor/cv-fonts/serif-bold.ttf"] },
    comic: { name: "Friendly", word: "Comic Sans MS", k: 0.92, files: ["../file-to-pdf/fonts/ComicRelief-Regular.ttf", "../file-to-pdf/fonts/ComicRelief-Bold.ttf"] },
    mono: { name: "Code", word: "Courier New", k: 0.84, files: ["../file-to-pdf/fonts/LiberationMono-Regular.ttf", "../file-to-pdf/fonts/LiberationMono-Bold.ttf"] },
    // Only fetched when a card has letters or signs that the chosen font does not have
    signs: { spare: true, word: "Arial", k: 1, files: ["../file-to-pdf/fonts/DejaVuSans-Regular.ttf", "../file-to-pdf/fonts/DejaVuSans-Bold.ttf"] },
    chinese: { spare: true, word: "Microsoft YaHei", k: 1, files: ["../file-to-pdf/fonts/NotoSansSC-Regular.ttf"] },
  };
  const PAPER = { a4: { name: "A4", w: 210 * MM, h: 297 * MM }, letter: { name: "US Letter", w: 612, h: 792 } };
  const GRID = { 2: [1, 2], 4: [2, 2], 6: [2, 3], 8: [2, 4], 9: [3, 3] };   // columns and rows on an upright page. A wide page swaps them.
  const SIZES = { s: 0.082, m: 0.105, l: 0.135, xl: 0.17 }, MARGINS = { none: 0, small: 5, normal: 10, wide: 15 };   // text: part of the card's height. Margins: mm.
  const INSET = 2 * MM, SMALLEST = 6;   // the gap between a card and its cut line, and the smallest text that shrinking may use (points)

  // The Compute Lounge icon (images/brand/computelounge-icon-transparent.svg), printed faintly in each card's top right corner.
  // 44 by 40 units, starting at 10, 12. A part with no colour of its own takes the card's text colour, so it shows on light and dark cards.
  const MARK = [[null, "M14 12h12v4H14zM10 16h4v20h-4zM26 16h4v4h-4zM26 32h4v4h-4zM14 36h12v4H14zM34 12h4v24h16v4H34z"]].concat(["#e8201a", "#ff7a1a", "#f5e51b", "#22c03a", "#22d3ee"].map((c, i) => [c, "M" + (10 + i * 8.08).toFixed(2) + " 52h8.08l3.6-6h-8.08z"])), FAINT = 0.5;
  function drawMark(ctx, m) {
    ctx.save(); ctx.globalAlpha = FAINT; ctx.translate(m.x, m.y); ctx.scale(m.w / 44, m.w / 44); ctx.translate(-10, -12);
    for (const part of MARK) { ctx.fillStyle = part[0] || m.color; ctx.fill(new Path2D(part[1])); }
    ctx.restore();
  }
  const marks = {};
  function markPicture(color) {   // the same as a PNG, for PowerPoint
    if (!marks[color]) { const c = document.createElement("canvas"); c.width = 440; c.height = 400; drawMark(c.getContext("2d"), { x: 0, y: 0, w: 440, color: color }); marks[color] = c.toDataURL(); }
    return marks[color];
  }

  const rgb = (hex) => [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16));
  const light = (hex) => { const c = rgb(hex).map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }); return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]; };
  const contrast = (a, b) => { const x = light(a), y = light(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };

  /* ---------- 2. Fonts ---------- */
  const fonts = {}, loading = {};   // fonts: name -> { files: [bytes], has: [function], family }
  // Which letters a font file has, from its "cmap" table.
  function letters(buffer) {
    const v = new DataView(buffer), n = v.getUint16(4), groups = []; let cmap = 0;
    for (let i = 0; i < n; i++) if (v.getUint32(12 + i * 16) === 0x636d6170) cmap = v.getUint32(12 + i * 16 + 8);
    for (let i = 0; i < v.getUint16(cmap + 2); i++) {
      const at = cmap + v.getUint32(cmap + 4 + i * 8 + 4), kind = v.getUint16(at), platform = v.getUint16(cmap + 4 + i * 8);
      if (platform !== 0 && platform !== 3) continue;
      if (kind === 12) for (let k = 0; k < v.getUint32(at + 12); k++) groups.push([v.getUint32(at + 16 + k * 12), v.getUint32(at + 20 + k * 12)]);
      if (kind === 4) { const x2 = v.getUint16(at + 6); for (let k = 0; k < x2; k += 2) { const end = v.getUint16(at + 14 + k), start = v.getUint16(at + 16 + x2 + k); if (start !== 0xffff) groups.push([start, end]); } }
    }
    groups.sort((a, b) => a[0] - b[0]); const known = new Map();
    return (c) => { if (!known.has(c)) known.set(c, groups.some((g) => c >= g[0] && c <= g[1])); return known.get(c); };
  }
  function loadFont(name) {
    if (!loading[name]) {
      loading[name] = Promise.all(FONTS[name].files.map(async (file, i) => {
        const r = await fetch(here(file)); if (!r.ok) throw new Error("font");
        const bytes = await r.arrayBuffer(), face = new FontFace("Flash " + name, bytes.slice(0), { weight: i ? "700" : "400" });
        await face.load(); document.fonts.add(face); return bytes;
      })).then((files) => { widths.clear(); fonts[name] = { files: files, has: files.map(letters) }; });
      loading[name].catch(() => { loading[name] = null; });
    }
    return loading[name];
  }
  const codes = (s) => [...s].map((c) => c.codePointAt(0)).filter((c) => c > 32);
  // Gets the chosen font, and the spare ones if the cards need them. Gives back any signs that no font has.
  async function ready(cards, name) {
    await loadFont(name);
    let left = [...new Set(codes(cards.map((c) => c.front + c.back).join("")))].filter((c) => !fonts[name].has.every((has) => has(c)));
    for (const spare of ["signs", "chinese"]) { if (!left.length) break; if (spare === "chinese" && !left.some((c) => c > 0x2e7f)) break; await loadFont(spare); left = left.filter((c) => !fonts[spare].has[0](c)); }
    return left.map((c) => String.fromCodePoint(c)).filter((c) => !/[\ufe0f\u200d]/.test(c));
  }
  function fontFor(c, name, bold) {
    if (c <= 32) return name;
    const own = fonts[name]; if (own && own.has[bold && own.has[1] ? 1 : 0](c)) return name;
    for (const spare of ["signs", "chinese"]) if (fonts[spare] && fonts[spare].has[0](c)) return spare;
    return name;
  }
  function runs(text, name, bold) {   // cuts a line where the font has to change
    const out = [];
    for (const ch of text) { const f = ch === " " && out.length ? out[out.length - 1].font : fontFor(ch.codePointAt(0), name, bold), last = out[out.length - 1]; if (last && last.font === f) last.text += ch; else out.push({ font: f, text: ch }); }
    return out;
  }
  const pen = document.createElement("canvas").getContext("2d"), widths = new Map();
  function setFont(ctx, font, size, bold) { ctx.font = (bold ? "700 " : "400 ") + size + "px 'Flash " + font + "', sans-serif"; ctx.fontKerning = "none"; if ("textRendering" in ctx) ctx.textRendering = "optimizeSpeed"; }   // plain spacing, as in the PDF
  function width(text, name, size, bold) {
    const k = name + (bold ? 1 : 0) + text;
    if (!widths.has(k)) { let w = 0; for (const r of runs(text, name, bold)) { setFont(pen, r.font, 100, bold); w += pen.measureText(r.text).width; } if (widths.size > 20000) widths.clear(); widths.set(k, w / 100); }
    return widths.get(k) * size;
  }

  /* ---------- 3. One side of a card ---------- */
  function wrap(text, name, size, bold, max) {
    const lines = [], wide = (s) => width(s, name, size, bold);
    for (const para of text.split("\n")) {
      let line = "";
      // A line can break at a space, and between Chinese, Japanese or Korean letters
      for (let word of para.split(/(?<=\s)|(?<=[\u3040-\u9fff\uac00-\ud7af\uff00-\uffef])/u)) {
        if (wide((line + word).trimEnd()) <= max) { line += word; continue; }
        if (line.trim()) lines.push(line.trimEnd());
        while (wide(word.trimEnd()) > max && [...word].length > 1) { const c = [...word]; let n = c.length - 1; while (n > 1 && wide(c.slice(0, n).join("")) > max) n--; lines.push(c.slice(0, n).join("")); word = c.slice(n).join(""); }   // one very long word
        line = word;
      }
      lines.push(line.trimEnd());
    }
    return lines;
  }
  // The words on each side, after the layout has been applied.
  function sides(card, d) {
    if (d.layout === "cloze") { const c = make.cloze(card); return { front: c.front, back: c.back, labels: ["Fill in the blank", "Answer"] }; }
    const qa = d.layout === "qa" || card.kind === "qa";
    return { front: d.layout === "qa" ? make.ask(card) : make.strip(card.front), back: make.strip(card.back), labels: d.layout === "image" ? ["", ""] : qa ? ["Question", "Answer"] : ["Term", "Definition"] };
  }
  // d: the design. w, h: the card's size in points. Gives { w, h, fill, border, items, over } where over means that the words do not fit.
  function scene(card, side, d, w, h) {
    const s = sides(card, d), front = side === "front", left = d.layout === "qa", unit = Math.min(h, w * 0.75), pad = Math.max(6, unit * 0.075), k = FONTS[d.font].k;
    const out = { w: w, h: h, fill: front ? d.front : d.back, items: [], border: null, radius: { square: 0, round: unit * 0.06, extra: unit * 0.15 }[d.corner], over: false };
    if (d.border !== "none") out.border = { color: d.line, style: d.border, width: { thin: 1, thick: 3, dashed: 1.5, double: 1 }[d.border] * Math.max(0.7, Math.min(1.6, unit / 180)) };
    const edge = pad + (d.border === "double" ? unit * 0.03 : 0) + (d.corner === "extra" ? unit * 0.02 : 0); let top = edge;
    const mh = unit * 0.11, mw = mh * 1.1;
    out.items.push({ t: "mark", x: w - edge * 0.85 - mw, y: edge * 0.85, w: mw, h: mh, color: d.ink });
    const label = d.labels ? s.labels[front ? 0 : 1] : "";
    if (label) { const size = Math.max(6, unit * 0.052) * k; out.items.push({ t: "text", role: "label", text: label, x: edge, y: top + size, size: size, bold: true, color: d.line, runs: runs(label, d.font, true) }); top += size * 1.5; }
    top = Math.max(top, edge * 0.85 + mh);   // words and pictures stay below the watermark
    if (front && card.img) {   // the picture goes above the words
      const room = h - top - edge, box = room * (card.front.trim() ? (d.layout === "image" ? 0.68 : 0.5) : 1), fit = Math.min((w - edge * 2) / card.iw, box / card.ih);
      out.items.push({ t: "img", src: card.img, alt: card.alt || "", x: (w - card.iw * fit) / 2, y: top + (box - card.ih * fit) / 2, w: card.iw * fit, h: card.ih * fit }); top += box + unit * 0.02;
    }
    const text = s[side].trim(), bold = front && d.layout !== "cloze" || !front && d.layout === "cloze", room = { w: w - edge * 2, h: h - top - edge };
    const size = Math.min(44, unit * SIZES[d.size]) * k * (bold ? 1 : 0.78) * ((front ? card.fitFront : card.fitBack) || 1), lead = size * 1.25;
    const lines = text ? wrap(text, d.font, size, bold, room.w) : [], tall = lines.length * lead;
    out.over = tall > room.h + 0.5; out.size = size; out.box = { x: edge, y: top, w: room.w, h: room.h, text: text, bold: bold, left: left };
    let y = top + Math.max(0, (room.h - tall) / 2) - (label && !card.img ? Math.min(top - edge, Math.max(0, (room.h - tall) / 2)) / 2 : 0);
    lines.forEach((line) => { const lw = width(line, d.font, size, bold); out.items.push({ t: "text", role: "main", text: line, x: left ? edge : (w - lw) / 2, y: y + size * 0.98, size: size, bold: bold, color: d.ink, runs: runs(line, d.font, bold) }); y += lead; });
    return out;
  }
  // The largest text size (as a part of the normal one) at which this side fits, or 0 when even the smallest text does not.
  function shrink(card, side, d, w, h) {
    const field = side === "front" ? "fitFront" : "fitBack", trial = Object.assign({}, card);
    for (let k = 1; k > 0.1; k -= 0.04) { trial[field] = k; const s = scene(trial, side, d, w, h); if (s.size < SMALLEST) return 0; if (!s.over) return k; }
    return 0;
  }

  /* ---------- 4. Drawing on a canvas ---------- */
  const pictures = new Map();
  const picture = (src) => { if (!pictures.has(src)) { const i = new Image(); i.src = src; pictures.set(src, i.decode().then(() => i, () => null)); } return pictures.get(src); };
  const loadPictures = async (cards) => { const map = new Map(); await Promise.all(cards.filter((c) => c.img).map(async (c) => { map.set(c.img, await picture(c.img)); })); return map; };
  function outline(ctx, x, y, w, h, r) { ctx.beginPath(); if (r) ctx.roundRect(x, y, w, h, Math.min(r, w / 2, h / 2)); else ctx.rect(x, y, w, h); }
  function paint(ctx, s, pics) {   // draws a scene at 0, 0. The caller has set the scale.
    ctx.save(); outline(ctx, 0, 0, s.w, s.h, s.radius); ctx.fillStyle = s.fill; ctx.fill();
    if (s.border) {
      const b = s.border; ctx.strokeStyle = b.color; ctx.lineWidth = b.width; if (b.style === "dashed") ctx.setLineDash([b.width * 4, b.width * 3]);
      outline(ctx, b.width / 2, b.width / 2, s.w - b.width, s.h - b.width, Math.max(0, s.radius - b.width / 2)); ctx.stroke(); ctx.setLineDash([]);
      if (b.style === "double") { const g = b.width * 3; outline(ctx, g, g, s.w - g * 2, s.h - g * 2, Math.max(0, s.radius - g)); ctx.stroke(); }
    }
    outline(ctx, 0, 0, s.w, s.h, s.radius); ctx.clip();
    for (const i of s.items) {
      if (i.t === "mark") { drawMark(ctx, i); continue; }
      if (i.t === "img") { const p = pics && pics.get(i.src); if (p) ctx.drawImage(p, i.x, i.y, i.w, i.h); continue; }
      ctx.fillStyle = i.color; ctx.textBaseline = "alphabetic"; let x = i.x;
      for (const r of i.runs) { setFont(ctx, r.font, i.size, i.bold); ctx.fillText(r.text, x, i.y); x += ctx.measureText(r.text).width; }
    }
    ctx.restore();
  }

  /* ---------- 5. Sheets of paper ---------- */
  function page(d) {
    const wide = d.turn === "landscape", p = PAPER[d.paper], W = wide ? p.h : p.w, H = wide ? p.w : p.h, g = GRID[d.per], cols = wide ? g[1] : g[0], rows = wide ? g[0] : g[1], m = MARGINS[d.margin] * MM;
    const cw = (W - m * 2) / cols, ch = (H - m * 2) / rows, fold = d.sides === "fold", across = fold && cw >= ch;   // a folded card is cut out with its front and back side by side (or one above the other), then folded
    return { W: W, H: H, cols: cols, rows: rows, m: m, cw: cw, ch: ch, fold: fold, across: across, w: (across ? cw / 2 : cw) - INSET * 2, h: (fold && !across ? ch / 2 : ch) - INSET * 2 };
  }
  // Every sheet side in printing order. A cell is { i: card number, side, x, y, w, h, turned }.
  // Double-sided backs: the paper turns over around an upright line when an upright page is flipped on its long edge, or a wide page on its
  // short edge, so the columns swap. In the other two cases it turns around a level line, so the rows swap and each back is turned
  // upside down. Either way a cut-out card turns over like the page of a book.
  function sheets(count, d) {
    const g = page(d), out = [], per = d.per, upright = (d.turn === "portrait") === (d.sides === "long");
    for (let first = 0; first < count; first += per) {
      const front = [], back = [];
      for (let i = first; i < Math.min(count, first + per); i++) {
        const c = (i - first) % g.cols, r = Math.floor((i - first) / g.cols), x = g.m + c * g.cw, y = g.m + r * g.ch, size = { w: g.w, h: g.h };
        front.push(Object.assign({ i: i, side: "front", x: x + INSET, y: y + INSET, turned: false }, size));
        if (g.fold) front.push(Object.assign({ i: i, side: "back", x: x + INSET + (g.across ? g.cw / 2 : 0), y: y + INSET + (g.across ? 0 : g.ch / 2), turned: !g.across }, size));   // below the fold the back is upside down, so it reads the right way once folded
        else back.push(Object.assign({ i: i, side: "back", x: g.m + (upright ? g.cols - 1 - c : c) * g.cw + INSET, y: g.m + (upright ? r : g.rows - 1 - r) * g.ch + INSET, turned: !upright }, size));
      }
      out.push({ side: g.fold ? "fold" : "front", sheet: out.length, cells: front });
      if (!g.fold) out.push({ side: "back", cells: back });
    }
    return out;
  }
  function guides(d, s) {   // cut lines (all but backs) and fold lines: [x1, y1, x2, y2, isFold]
    const g = page(d), lines = [];
    if (d.cut && s.side !== "back") {
      for (let c = 0; c <= g.cols; c++) lines.push([g.m + c * g.cw, 0, g.m + c * g.cw, g.H, false]);
      for (let r = 0; r <= g.rows; r++) lines.push([0, g.m + r * g.ch, g.W, g.m + r * g.ch, false]);
    }
    if (g.fold) s.cells.filter((c) => c.side === "front").forEach((c) => { const x = c.x - INSET, y = c.y - INSET; lines.push(g.across ? [x + g.cw / 2, y, x + g.cw / 2, y + g.ch, true] : [x, y + g.ch / 2, x + g.cw, y + g.ch / 2, true]); });
    return lines.filter((l) => !(l[0] === l[2] && (l[0] <= 0 || l[0] >= g.W)) && !(l[1] === l[3] && (l[1] <= 0 || l[1] >= g.H)));   // none along the edge of the paper
  }
  function paintSheet(ctx, s, cards, d, pics) {
    const g = page(d); ctx.fillStyle = "#fff"; ctx.fillRect(0, 0, g.W, g.H);
    for (const l of guides(d, s)) { ctx.beginPath(); ctx.moveTo(l[0], l[1]); ctx.lineTo(l[2], l[3]); ctx.strokeStyle = "#9a9a9a"; ctx.lineWidth = 0.6; ctx.setLineDash(l[4] ? [1.5, 3] : [5, 4]); ctx.stroke(); ctx.setLineDash([]); }
    for (const c of s.cells) { ctx.save(); if (c.turned) { ctx.translate(c.x + c.w, c.y + c.h); ctx.rotate(Math.PI); } else ctx.translate(c.x, c.y); paint(ctx, scene(cards[c.i], c.side, d, c.w, c.h), pics); ctx.restore(); }
  }

  /* ---------- 6. PDF ---------- */
  const scripts = {};
  function script(path, get) {   // a library, fetched only when it is needed
    if (!scripts[path]) { scripts[path] = new Promise((ok, no) => { const s = document.createElement("script"); s.src = here(path); s.onload = () => ok(get()); s.onerror = () => { scripts[path] = null; s.remove(); no(new Error("library")); }; document.head.appendChild(s); }); }
    return scripts[path];
  }
  // Letter outlines must start on even positions in a small font file, or viewers leave gaps (the same repair as in file-to-pdf/js/convert/pdf.js).
  function evenLetters(sub) {
    const add = sub && sub._addGlyph; if (!add) return;
    sub._addGlyph = function (id) { const r = add.call(this, id), g = this.glyf[r], extra = -g.length & 3; if (extra) { this.glyf[r] = g.constructor.concat([g, g.constructor.alloc(extra)]); this.offset += extra; } return r; };
  }
  async function pdf(cards, d, title, progress) {
    const [L, kit] = await Promise.all([script("vendor/pdf-lib.min.js", () => window.PDFLib), script("vendor/fontkit.umd.min.js", () => window.fontkit)]);
    await ready(cards, d.font);
    const doc = await L.PDFDocument.create(), g = page(d), list = sheets(cards.length, d), used = {}, images = new Map(), col = (hex) => L.rgb.apply(null, rgb(hex).map((v) => v / 255));
    doc.registerFontkit(kit); doc.setTitle(title, { showInWindowTitleBar: true }); doc.setCreator("Compute Lounge Flash Card Builder"); doc.setLanguage("en");
    // The print window is told how to turn the paper over. Not every printer program listens.
    if (!g.fold) doc.catalog.getOrCreateViewerPreferences().setDuplex(d.sides === "long" ? L.Duplex.DuplexFlipLongEdge : L.Duplex.DuplexFlipShortEdge);
    doc.catalog.getOrCreateViewerPreferences().setPrintScaling(L.PrintScaling.None);
    const font = async (name, bold) => { const files = fonts[name].files, n = bold && files[1] ? 1 : 0, k = name + n; if (!used[k]) { used[k] = await doc.embedFont(files[n], { subset: true, features: { liga: false, clig: false, dlig: false, calt: false, kern: false } }); evenLetters(used[k].embedder.subset); } return used[k]; };
    const image = async (src) => { if (!images.has(src)) images.set(src, /^data:image\/png/.test(src) ? await doc.embedPng(src) : await doc.embedJpg(src)); return images.get(src); };
    const shape = (x, y, w, h, r) => { r = Math.min(r, w / 2, h / 2); return r ? `M${x + r} ${y}H${x + w - r}A${r} ${r} 0 0 1 ${x + w} ${y + r}V${y + h - r}A${r} ${r} 0 0 1 ${x + w - r} ${y + h}H${x + r}A${r} ${r} 0 0 1 ${x} ${y + h - r}V${y + r}A${r} ${r} 0 0 1 ${x + r} ${y}Z` : `M${x} ${y}H${x + w}V${y + h}H${x}Z`; };
    for (let n = 0; n < list.length; n++) {
      const p = doc.addPage([g.W, g.H]);
      for (const l of guides(d, list[n])) p.drawLine({ start: { x: l[0], y: g.H - l[1] }, end: { x: l[2], y: g.H - l[3] }, thickness: 0.6, color: L.rgb(0.6, 0.6, 0.6), dashArray: l[4] ? [1.5, 3] : [5, 4] });
      for (const c of list[n].cells) {
        const s = scene(cards[c.i], c.side, d, c.w, c.h), b = s.border;
        // From here 0, 0 is the card's top left corner, with y going down as negative numbers
        p.pushOperators(L.pushGraphicsState(), c.turned ? L.concatTransformationMatrix(-1, 0, 0, -1, c.x + c.w, g.H - c.y - c.h) : L.concatTransformationMatrix(1, 0, 0, 1, c.x, g.H - c.y));
        p.drawSvgPath(shape(0, 0, s.w, s.h, s.radius), { x: 0, y: 0, color: col(s.fill) });
        if (b) {
          const line = (o) => p.drawSvgPath(shape(o, o, s.w - o * 2, s.h - o * 2, Math.max(0, s.radius - o)), { x: 0, y: 0, borderColor: col(b.color), borderWidth: b.width, borderDashArray: b.style === "dashed" ? [b.width * 4, b.width * 3] : undefined });
          line(b.width / 2); if (b.style === "double") line(b.width * 3);
        }
        for (const i of s.items) {
          if (i.t === "mark") { const k = i.w / 44; MARK.forEach((part) => p.drawSvgPath(part[1], { x: i.x - 10 * k, y: 12 * k - i.y, scale: k, color: col(part[0] || i.color), opacity: FAINT })); continue; }
          if (i.t === "img") { p.drawImage(await image(i.src), { x: i.x, y: -i.y - i.h, width: i.w, height: i.h }); continue; }
          let x = i.x;
          for (const r of i.runs) { const f = await font(r.font, i.bold), has = fonts[r.font].has[i.bold && fonts[r.font].has[1] ? 1 : 0], t = [...r.text].filter((ch) => ch === " " || has(ch.codePointAt(0))).join(""); if (t) p.drawText(t, { x: x, y: -i.y, size: i.size, font: f, color: col(i.color) }); x += width(r.text, r.font, i.size, i.bold); }
        }
        p.pushOperators(L.popGraphicsState());
      }
      if (progress) progress((n + 1) / list.length); await new Promise((r) => setTimeout(r, 0));
    }
    return new Blob([await doc.save()], { type: "application/pdf" });
  }

  window.FlashPrint = { THEMES: THEMES, FONTS: FONTS, PAPER: PAPER, contrast: contrast, ready: ready, sides: sides, scene: scene, shrink: shrink, paint: paint, markPicture: markPicture, loadPictures: loadPictures, page: page, sheets: sheets, guides: guides, paintSheet: paintSheet, pdf: pdf, script: script, here: here };
})();
