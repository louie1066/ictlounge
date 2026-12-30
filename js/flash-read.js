/* Flash Card Builder: reads study material in the browser (tools/flash-cards.html). Nothing is uploaded.
   window.FlashRead = { ACCEPT, MAX_MB, read(file, { progress }) }
   read() resolves to { name, kind, sections: [{ title, blocks }], tables: [{ name, rows }], notes }.
   A block is { t:"h", text, level }, { t:"p"|"li", text, lead? } or { t:"row", cells, head? }.
   Errors have .friendly = true and .code: "type", "size", "empty", "password", "scan", "damaged" or "load".
   Everything taken from a file is returned as a plain string. Libraries are only loaded when a file needs them.
   1. Helpers   2. PDF   3. Office files (Word, PowerPoint, Excel)   4. CSV, text and Markdown   5. read() */
(function () {
  "use strict";
  const me = document.currentScript, HERE = me ? me.src : location.href;
  const at_ = (path) => new URL(path, HERE).href;
  const ACCEPT = ".pdf,.docx,.pptx,.xlsx,.csv,.txt,.md,.markdown", MAX_MB = 10, MB = 1048576;
  const MAX_ROWS = 2000, MAX_COLS = 26, MAX_UNPACKED = 200 * MB, MAX_PART = 60 * MB;

  /* ---------- 1. Helpers ---------- */
  const fail = (code, message) => Object.assign(new Error(message), { friendly: true, code: code });
  const damaged = (what) => fail("damaged", "This file is damaged, or it is not really " + what + ". Save a new copy and try again.");
  const emptyFile = () => fail("empty", "There are no words in this file. Choose a file with some text in it.");
  // Tidies one piece of text: joins split ligatures, drops control characters and squashes spaces.
  const clean = (s) => String(s == null ? "" : s).replace(/[\uFB00-\uFB06]/g, (c) => c.normalize("NFKC"))
    .replace(/[\u00AD\u200B-\u200D\uFEFF]/g, "").replace(/[\u0000-\u001F\u007F-\u009F]/g, " ").replace(/\s+/g, " ").trim();
  const plural = (n, word) => n + " " + word + (n === 1 ? "" : "s");
  const letters = (s) => (s.match(/[\p{L}\p{N}]/gu) || []).length;
  const block = (t, text, lead) => { const b = { t: t, text: text }; lead = clean(lead); if (lead && lead.length < text.length && text.startsWith(lead)) b.lead = lead; return b; };
  // Lines that are each worth keeping apart: questions, answers, "term - meaning", "term: meaning", bullets.
  const BULLET = /^(?:[•●◦▪‣∙·○■□➢►✓✔❖\uF0B7\uF0A7\uF076\uF0D8\uF0FC]\s*|[-–—*+]\s+|(?:\d{1,2}|[a-z])[.)]\s+)/;
  const PAIR = /^(?:(?:Q|A|Question|Answer)\s*\d{0,3}\s*[:.)]\s*\S|[^.!?]{1,60}?(?:\s[-–—=]\s|\t)\s*\S|[^:.!?]{1,40}:\s+\S)/i;
  // Joins a wrapped line to the one before, mending a word that was split with a hyphen.
  const join = (a, b) => (!a ? b : /\p{Ll}-$/u.test(a) && /^\p{Ll}/u.test(b) ? a.slice(0, -1) + b : /\u00AD$/.test(a) ? a.slice(0, -1) + b : a + " " + b);
  // Splits a list of blocks into sections at headings of level 1 and 2.
  function split(blocks, title) {
    const out = []; let now = null;
    for (const b of blocks) {
      if (b.t === "h" && b.level <= 2) out.push(now = { title: b.text, blocks: [] });
      else if (!now) out.push(now = { title: title, blocks: [] });
      now.blocks.push(b);
    }
    return out;
  }
  const scripts = new Map();
  function loadScript(path, name) {
    if (window[name]) return Promise.resolve(window[name]);
    if (!scripts.has(path)) scripts.set(path, new Promise((ok, no) => {
      const s = document.createElement("script");
      s.src = at_(path); s.onload = () => ok(window[name]);
      s.onerror = () => { scripts.delete(path); s.remove(); no(loadFailed()); };
      document.head.append(s);
    }));
    return scripts.get(path);
  }
  const loadFailed = () => fail("load", "Part of this tool could not be loaded. Check your internet connection, reload the page and try again.");

  /* ---------- 2. PDF ---------- */
  let pdfLib = null;
  function loadPdfJs() {
    if (!pdfLib) {
      const dir = at_("vendor/pdfjs-6.5.438/");
      pdfLib = import(dir + "pdf.min.mjs").then((m) => { m.GlobalWorkerOptions.workerSrc = dir + "pdf.worker.min.mjs"; return m; });
      pdfLib.catch(() => { pdfLib = null; });
    }
    return pdfLib.catch(() => { throw loadFailed(); });
  }

  // One page as lines of text in reading order. Each line has segments: pieces with a wide gap between them (table cells).
  async function pageLines(page) {
    const content = await page.getTextContent(), view = page.view, bold = {};
    try { await page.getOperatorList(); } catch (e) { /* without the font names, nothing counts as bold */ }
    const isBold = (id) => {
      if (!(id in bold)) {
        let f = null; try { if (page.commonObjs.has(id)) f = page.commonObjs.get(id); } catch (e) { /* font not ready */ }
        bold[id] = !!f && (!!f.bold || !!f.black || /bold|black|heavy|semibold|demi/i.test(f.name || ""));
      }
      return bold[id];
    };
    const lines = []; let line = null;
    for (const it of content.items) {
      if (typeof it.str !== "string" || !it.str.trim()) { if (line && it.str) line.space = true; continue; }
      const m = it.transform, size = Math.round((Math.hypot(m[2], m[3]) || it.height || 10) * 10) / 10, x = m[4] - view[0], y = m[5] - view[1];
      const marker = line && line.segs.length === 1 && BULLET.test(line.segs[0].text + " ") && line.segs[0].text.length < 4;
      if (!line || Math.abs(y - line.y) > Math.max(size, line.size) * 0.45 || x < line.end - Math.max(size, line.size) * 1.5) {
        lines.push(line = { y: y, x: x, end: x, size: size, segs: [], space: false });
      }
      const gap = x - line.end;
      let seg = line.segs[line.segs.length - 1];
      if (!seg || (gap > Math.max(size, line.size) * 1.2 && !marker)) line.segs.push(seg = { x: x, text: "", runs: [] });
      const space = seg.text && (line.space || gap > size * 0.18 || marker) && !/\s$/.test(seg.text) && !/^\s/.test(it.str) ? " " : "";
      const b = isBold(it.fontName), run = seg.runs[seg.runs.length - 1];
      if (run && run.b === b) run.s += space + it.str; else seg.runs.push({ s: space + it.str, b: b });
      seg.text += space + it.str;
      if (it.str.trim().length > 2 || size > line.size) line.size = Math.max(size, seg.text === it.str ? size : line.size);
      line.end = x + it.width; line.space = false;
    }
    for (const l of lines) {
      for (const s of l.segs) {
        s.text = clean(s.text);
        const lead = []; for (const r of s.runs) { if (!r.b) break; lead.push(r.s); }
        s.lead = clean(lead.join(""));
      }
      l.segs = l.segs.filter((s) => s.text);
      l.text = l.segs.map((s) => s.text).join(" ");
      l.bold = l.segs.every((s) => s.lead === s.text);
      l.height = view[3] - view[1]; l.width = view[2] - view[0];
    }
    return lines.filter((l) => l.text);
  }

  // Takes out page numbers and the lines repeated at the top or bottom of page after page.
  function dropFurniture(pages) {
    const edge = (l) => l.y > l.height * 0.9 || l.y < l.height * 0.1;
    const key = (l) => l.text.toLowerCase().replace(/\d+/g, "#");
    const seen = new Map();
    pages.forEach((lines) => new Set(lines.filter(edge).map(key)).forEach((k) => seen.set(k, (seen.get(k) || 0) + 1)));
    const often = Math.max(2, Math.ceil(pages.length * 0.5));
    return pages.map((lines) => lines.filter((l) => !(edge(l) && (seen.get(key(l)) >= often || /^[-–—\s]*(page\s*)?(\d{1,4}|[ivxl]{1,6})(\s*(of|\/)\s*\d{1,4})?[-–—\s]*$/i.test(l.text)))));
  }

  // Turns the lines of every page into blocks. Each block remembers the page it came from.
  function pdfBlocks(pages) {
    const sizes = new Map(), pitches = [], right = [];
    pages.forEach((lines) => lines.forEach((l, i) => {
      sizes.set(l.size, (sizes.get(l.size) || 0) + l.text.length);
      const prev = lines[i - 1], d = prev ? prev.y - l.y : 0;
      if (prev && prev.size === l.size && d > l.size * 0.8 && d < l.size * 2.2) pitches.push(d / l.size);
      right.push(l.end / l.width);
    }));
    const body = [...sizes].sort((a, b) => b[1] - a[1])[0][0];
    pitches.sort((a, b) => a - b); right.sort((a, b) => a - b);
    const pitch = pitches[Math.floor(pitches.length * 0.3)] || 1.2, edgeX = right[Math.floor(right.length * 0.95)] || 0.9;
    const isHead = (l) => letters(l.text) > 1 && /\p{L}/u.test(l.text) && l.text.length < 120 && !BULLET.test(l.text) && l.segs.length === 1 &&
      (l.size >= body * 1.15 || (l.bold && l.size >= body * 0.98 && l.text.length < 70 && !/[.,;]$/.test(l.text) && !PAIR.test(l.text)));
    const headSizes = [...new Set(pages.flat().filter(isHead).map((l) => l.size))].sort((a, b) => b - a);

    const blocks = []; let cur = null, prev = null, table = null;
    pages.forEach((lines, p) => lines.forEach((l, i) => {
      const gap = i && prev ? prev.y - l.y : null, near = gap != null && gap > 0 && gap < l.size * pitch * 1.3;
      // Table rows: lines with two or more segments. A wrapped cell carries on under its own column.
      if (l.segs.length > 1) {
        const head = !table && l.segs.every((s) => s.lead === s.text);
        const b = { t: "row", cells: l.segs.map((s) => s.text), page: p };
        if (head) b.head = true;
        blocks.push(table = b); table.xs = l.segs.map((s) => s.x); cur = null; prev = l; return;
      }
      if (table) {
        const col = table.xs.findIndex((x) => Math.abs(x - l.x) < l.size * 0.6);
        if (col > 0 && gap != null && gap > 0 && gap < l.size * pitch * 1.25 && !isHead(l)) { table.cells[col] = join(table.cells[col], l.text); prev = l; return; }
        table = null;
      }
      if (isHead(l)) {
        const level = Math.min(3, headSizes.indexOf(l.size) + 1);
        if (cur && cur.t === "h" && cur.page === p && cur.size === l.size && near) cur.text = join(cur.text, l.text);
        else blocks.push(cur = { t: "h", text: l.text, level: level, page: p, size: l.size });
        prev = l; return;
      }
      const mark = BULLET.exec(l.text), seg = l.segs[0];
      let fresh = !cur || cur.t === "h" || !!mark || Math.abs(l.size - cur.size) > 1;
      if (!fresh) {
        const ended = /[.!?:;]["”')\]]?$/.test(prev.text), word = l.text.split(" ")[0].length * l.size * 0.5;
        const short = prev.end + word + l.size * 0.3 < prev.width * edgeX;   // the next word would have fitted, so the line was ended on purpose
        if (i === 0) fresh = !(cur.page === p - 1 && !ended && /^\p{Ll}/u.test(l.text));
        else if (!near) fresh = true;
        else if (short && (ended || PAIR.test(l.text) || (seg.lead && seg.lead !== seg.text) || /^\p{Lu}/u.test(l.text))) fresh = true;
        else if (cur.t === "li" && l.x < cur.x - l.size * 0.3) fresh = true;
      }
      if (fresh) {
        const text = mark ? l.text.slice(mark[0].length).trim() : l.text;
        const lead = mark ? seg.lead.slice(mark[0].trim().length).trim() : seg.lead;
        cur = { t: mark ? "li" : "p", text: text, lead: lead, page: p, size: l.size, x: l.x };
        blocks.push(cur);
      } else {
        if (cur.lead && cur.lead === cur.text && seg.lead) cur.lead = join(cur.lead, seg.lead);
        cur.text = join(cur.text, l.text);
      }
      prev = l;
    }));
    return blocks.filter((b) => b.t === "row" || b.text);
  }

  function pdfSections(blocks, title) {
    const strip = (b) => (b.t === "h" ? { t: "h", text: b.text, level: b.level } : b.t === "row" ? Object.assign({ t: "row", cells: b.cells }, b.head ? { head: true } : null) : block(b.t, b.text, b.lead));
    if (blocks.some((b) => b.t === "h" && b.level <= 2)) return split(blocks.map(strip), title);
    const out = [], last = Math.max(...blocks.map((b) => b.page)) + 1;
    for (let a = 0; a < last; a += 5) {
      const some = blocks.filter((b) => b.page >= a && b.page < a + 5), end = Math.min(a + 5, last);
      if (some.length) out.push({ title: end === a + 1 ? "Page " + end : "Pages " + (a + 1) + " to " + end, blocks: some.map(strip) });
    }
    return out;
  }

  async function readPdf(file, out, progress) {
    const data = new Uint8Array(await file.arrayBuffer());
    if (!String.fromCharCode(...data.subarray(0, 1024)).includes("%PDF-")) throw damaged("a PDF");
    const lib = await loadPdfJs(), dir = at_("vendor/pdfjs-6.5.438/");
    const task = lib.getDocument({ data: data, cMapUrl: dir + "cmaps/", cMapPacked: true, standardFontDataUrl: dir + "standard_fonts/", disableFontFace: true, fontExtraProperties: true, enableXfa: false, verbosity: 0 });
    try {
      const doc = await task.promise, pages = []; let blank = 0;
      for (let n = 1; n <= doc.numPages; n++) {
        const page = await doc.getPage(n), lines = await pageLines(page);
        if (letters(lines.map((l) => l.text).join("")) < 3) { blank++; pages.push([]); } else pages.push(lines);
        page.cleanup(); progress(n / doc.numPages);
      }
      const noText = () => fail("scan", "This PDF has no text that can be read. It is probably a scan, which means each page is a picture.");
      if (blank === doc.numPages) throw noText();
      const kept = dropFurniture(pages);
      if (!kept.some((l) => l.length)) throw noText();
      out.sections = pdfSections(pdfBlocks(kept), out.title);
      if (blank) out.notes.push(plural(blank, "page") + " had no text that can be read and " + (blank === 1 ? "was" : "were") + " left out.");
    } catch (e) {
      if (e && e.name === "PasswordException") throw fail("password", "This PDF is locked with a password. Save a copy without the password and try again.");
      throw e;
    } finally { task.destroy().catch(() => {}); }
  }

  /* ---------- 3. Office files ---------- */
  let X = null;   // the XML helpers from file-to-pdf, loaded the first time they are needed
  async function open(file, kind) {
    try { X = X || (await import(at_("../file-to-pdf/js/convert/ooxml.js"))); } catch (e) { throw loadFailed(); }
    let o, spent = 0;
    const tooBig = () => fail("size", "This file is too big once it is unpacked. Make it smaller, or split it into parts, and try again.");
    try { o = await X.openOffice(file, kind); } catch (e) {
      if (!e || e.name !== "UserError") throw e;
      const m = e.message;
      throw fail(/password/i.test(m) ? "password" : /old .* file/i.test(m) ? "type" : /too large|too much/i.test(m) ? "size" : /could not be loaded/i.test(m) ? "load" : "damaged", m);
    }
    let total = 0; o.zip.forEach((_, f) => { total += (f._data && f._data.uncompressedSize) || 0; });
    if (total > MAX_UNPACKED) throw tooBig();
    // Unpacks one part a piece at a time and stops if it grows too big, whatever size the zip claims it is.
    const unpack = (f) => new Promise((ok, no) => {
      const bits = [], stream = f.internalStream("uint8array"); let size = 0;
      stream.on("data", (d) => {
        size += d.length; spent += d.length; bits.push(d);
        if (size > MAX_PART || spent > MAX_UNPACKED) { stream.pause(); no(tooBig()); }
      }).on("error", () => no(damaged("an Office file"))).on("end", () => ok(new Blob(bits))).resume();
    });
    const seen = new Map();
    o.xml = async (path) => {
      if (!path) return null;
      if (!seen.has(path)) {
        const f = o.file(path); if (!f) return null;
        const buf = await (await unpack(f)).arrayBuffer(), head = new Uint8Array(buf, 0, Math.min(2, buf.byteLength));
        const text = new TextDecoder(head[0] === 0xFF ? "utf-16le" : head[0] === 0xFE ? "utf-16be" : "utf-8").decode(buf);
        const d = new DOMParser().parseFromString(text, "application/xml");
        if (d.getElementsByTagName("parsererror").length) throw damaged("an Office file");
        seen.set(path, d.documentElement);
      }
      return seen.get(path);
    };
    o.cx = seen;
    return o;
  }
  const on = (e) => !!e && !/^(0|false|off|none)$/.test(X.at(e, "val") || "");

  /* ----- Word ----- */
  async function readDocx(file, out, progress) {
    const o = await open(file, "docx"), rel = await o.rels(o.main), part = async (end) => { const r = o.byType(rel, end); return r && !r.external ? o.xml(r.target) : null; };
    const doc = await o.xml(o.main), styles = new Map();
    for (const s of X.kids(await part("styles"), "style")) {
      const pr = X.kid(s, "pPr"), outline = X.dig(pr, "outlineLvl"), b = X.dig(s, "rPr", "b");
      styles.set(X.at(s, "styleId"), {
        name: (X.at(X.kid(s, "name"), "val") || "").toLowerCase(), base: X.at(X.kid(s, "basedOn"), "val"),
        outline: outline ? Number(X.at(outline, "val")) : null, bold: b ? on(b) : null, num: X.at(X.dig(pr, "numPr", "numId"), "val"),
      });
    }
    const chain = (id) => { const list = []; while (styles.has(id) && list.length < 10) { list.push(styles.get(id)); id = styles.get(id).base; } return list; };
    const first = (list, key) => { const s = list.find((x) => x[key] != null); return s ? s[key] : null; };

    // Collects the text of one paragraph as runs; text boxes inside it are put aside to be read afterwards.
    function runs(el, style, list, boxes, depth) {
      if (depth > 40) return;
      for (const c of el.children) {
        const n = c.localName;
        if (n === "r") {
          const rpr = X.kid(c, "rPr"), b = X.kid(rpr, "b"), bold = b ? on(b) : first(chain(X.at(X.kid(rpr, "rStyle"), "val")), "bold") ?? first(style, "bold") ?? false;
          if (X.kid(rpr, "vanish")) continue;
          for (const t of c.children) {
            const k = t.localName;
            if (k === "t") list.push({ s: t.textContent, b: bold });
            else if (k === "tab" || k === "ptab") list.push({ s: "\t", b: bold });
            else if (k === "br" || k === "cr") { if (X.at(t, "type") !== "page") list.push({ s: "\n", b: bold }); }
            else if (k === "noBreakHyphen") list.push({ s: "-", b: bold });
            else if (k === "drawing" || k === "pict" || k === "object" || k === "AlternateContent") {
              const from = k === "AlternateContent" ? X.kid(t, "Choice") || X.kid(t, "Fallback") : t;
              if (from) boxes.push(...[...from.getElementsByTagName("*")].filter((e) => e.localName === "txbxContent"));
            }
          }
        } else if (n !== "pPr" && n !== "del" && n !== "moveFrom") runs(n === "AlternateContent" ? X.kid(c, "Choice") || X.kid(c, "Fallback") || c : c, style, list, boxes, depth + 1);
      }
    }
    function paragraph(p, blocks, depth) {
      const pr = X.kid(p, "pPr"), style = chain(X.at(X.kid(pr, "pStyle"), "val")), name = style.length ? style[0].name : "";
      if (/^toc|table of figures/.test(name)) return;
      const list = [], boxes = [];
      runs(p, style, list, boxes, 0);
      const ol = X.kid(pr, "outlineLvl"), outline = ol ? Number(X.at(ol, "val")) : first(style, "outline");
      const named = style.map((s) => /^heading (\d)/.exec(s.name)).find(Boolean);
      const level = name === "title" ? 1 : named ? Number(named[1]) : outline != null && outline < 9 ? outline + 1 : 0;
      const num = X.at(X.dig(pr, "numPr", "numId"), "val") ?? first(style, "num"), isItem = (num != null && num !== "0") || /^list (bullet|number)/.test(name);
      // A line break inside a paragraph starts a new block.
      let line = [], done = () => {
        const text = clean(line.map((r) => r.s).join(""));
        if (text) {
          let lead = ""; for (const r of line) { if (!r.b && r.s.trim()) break; lead += r.s; }
          blocks.push(level ? { t: "h", text: text, level: level } : block(isItem ? "li" : "p", text, lead));
        }
        line = [];
      };
      for (const r of list) if (r.s === "\n") done(); else line.push(r);
      done();
      if (depth < 4) for (const b of boxes) walk(b, blocks, depth + 1);
    }
    const cellText = (tc) => clean([...tc.getElementsByTagName("*")].filter((e) => e.localName === "p").map((p) => { const list = []; runs(p, [], list, [], 0); return list.map((r) => r.s).join(""); }).join(" "));
    function row(tr, blocks) {
      const cells = [], tcs = [];
      const find = (el, d) => { for (const c of el.children) if (c.localName === "tc") tcs.push(c); else if (d < 4 && c.localName !== "trPr") find(c, d + 1); };
      find(tr, 0);
      for (const tc of tcs) { const v = X.dig(tc, "tcPr", "vMerge"); cells.push(v && X.at(v, "val") !== "restart" ? "" : cellText(tc)); }
      if (!cells.some(Boolean)) return;
      const b = { t: "row", cells: cells };
      const allBold = () => tcs.every((tc) => [...tc.getElementsByTagName("*")].filter((e) => e.localName === "r" && e.textContent.trim()).every((r) => on(X.dig(r, "rPr", "b"))));
      if (on(X.dig(tr, "trPr", "tblHeader")) || (tr.previousElementSibling && tr.previousElementSibling.localName !== "tr" && allBold())) b.head = true;
      blocks.push(b);
    }
    function walk(el, blocks, depth) {
      if (depth > 40) return;
      for (const c of el.children) {
        const n = c.localName;
        if (n === "p") paragraph(c, blocks, depth);
        else if (n === "tr") row(c, blocks);
        else if (n === "AlternateContent") walk(X.kid(c, "Choice") || X.kid(c, "Fallback") || c, blocks, depth + 1);
        else if (n !== "del" && n !== "moveFrom" && n !== "sectPr") walk(c, blocks, depth + 1);
      }
    }
    const blocks = [], body = X.kid(doc, "body");
    if (!body) throw damaged("a Word file");
    walk(body, blocks, 0); progress(1);
    out.sections = split(blocks, out.title);
  }

  /* ----- PowerPoint ----- */
  async function readPptx(file, out, progress) {
    const o = await open(file, "pptx"), pres = await o.xml(o.main), rel = await o.rels(o.main);
    const slides = X.kids(X.kid(pres, "sldIdLst"), "sldId").map((e) => rel.get(X.rid(e))).filter((r) => r && !r.external && o.has(r.target));
    let hidden = 0;
    const para = (p) => {
      let text = "", lead = "", leading = true;
      for (const c of p.children) {
        if (c.localName === "br") { text += " "; continue; }
        if (c.localName !== "r" && c.localName !== "fld") continue;
        if (c.localName === "fld" && /^(slidenum|datetime)/.test(X.at(c, "type") || "")) continue;
        const t = (X.kid(c, "t") || {}).textContent || "", b = X.flag(X.kid(c, "rPr"), "b");
        if (!b && t.trim()) leading = false;
        if (leading) lead += t;
        text += t;
      }
      return { text: clean(text), lead: lead };
    };
    for (let i = 0; i < slides.length; i++) {
      const x = await o.xml(slides[i].target), srel = await o.rels(slides[i].target);
      if (X.at(x, "show") === "0" || X.at(x, "show") === "false") { hidden++; progress((i + 1) / slides.length); continue; }
      const blocks = []; let title = "";
      const walk = async (el, depth) => {
        if (depth > 30) return;
        for (const e of el.children) {
          const n = e.localName;
          if (n === "AlternateContent") { await walk(X.kid(e, "Choice") || X.kid(e, "Fallback") || e, depth + 1); continue; }
          if (e.firstElementChild && X.flag(X.kid(e.firstElementChild, "cNvPr"), "hidden")) continue;
          if (n === "grpSp") await walk(e, depth + 1);
          else if (n === "sp") {
            const ph = e.firstElementChild && X.dig(e.firstElementChild, "nvPr", "ph"), type = ph ? X.at(ph, "type") || "obj" : "";
            if (/^(sldNum|ftr|dt|hdr|sldImg)$/.test(type)) continue;
            const paras = X.kids(X.kid(e, "txBody"), "p");
            if (/^(title|ctrTitle)$/.test(type) && !title) { title = clean(paras.map((p) => para(p).text).join(" ")); continue; }
            for (const p of paras) {
              const q = para(p); if (!q.text) continue;
              const pr = X.kid(p, "pPr"), bullet = X.kid(pr, "buChar") || X.kid(pr, "buAutoNum") || X.kid(pr, "buBlip");
              const item = !X.kid(pr, "buNone") && (!!bullet || type === "body" || type === "obj");
              blocks.push(block(item ? "li" : "p", q.text, q.lead));
            }
          } else if (n === "graphicFrame") {
            const g = X.dig(e, "graphic", "graphicData"), tbl = X.kid(g, "tbl"), dgm = X.kid(g, "relIds");
            if (tbl) {
              const head = X.flag(X.kid(tbl, "tblPr"), "firstRow");
              X.kids(tbl, "tr").forEach((tr, r) => {
                const cells = X.kids(tr, "tc").map((tc) => clean(X.kids(X.kid(tc, "txBody"), "p").map((p) => para(p).text).join(" ")));
                if (cells.some(Boolean)) blocks.push(Object.assign({ t: "row", cells: cells }, head && !r ? { head: true } : null));
              });
            } else if (dgm) {   // SmartArt keeps its words in a part of its own
              const dm = [...dgm.attributes].find((a) => a.localName === "dm"), r = dm && srel.get(dm.value);
              for (const point of X.kids(X.kid(r && (await o.xml(r.target)), "ptLst"), "pt")) {
                for (const p of X.kids(X.kid(point, "t"), "p")) { const q = para(p); if (q.text) blocks.push(block("li", q.text, q.lead)); }
              }
            }
          }
        }
      };
      const tree = X.dig(x, "cSld", "spTree");
      if (tree) await walk(tree, 0);
      if (title || blocks.length) out.sections.push({ title: title || "Slide " + (i + 1), blocks: blocks });
      progress((i + 1) / slides.length);
    }
    if (hidden) out.notes.push(plural(hidden, "hidden slide") + (hidden === 1 ? " was" : " were") + " left out.");
  }

  /* ----- Excel ----- */
  const MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ");
  function cellNumber(SSF, n, code, d1904) {
    const plain = () => String(Number(n.toPrecision(15)));
    try {
      if (code === 0 || code === "General") return plain();
      const fmt = typeof code === "string" ? code : SSF.get_table()[code];
      if (fmt && SSF.is_date(fmt)) {
        const d = SSF.parse_date_code(n, { date1904: d1904 }), bare = fmt.replace(/"[^"]*"|\[\$[^\]]*\]|\\./g, "");
        const hasDay = /d/i.test(bare), hasTime = /[hs]/i.test(bare);   // month-and-year and time-only formats are left to SSF
        if (d && hasDay) return d.d + " " + MONTHS[d.m - 1] + " " + d.y + (hasTime && (d.H || d.M) ? " " + String(d.H).padStart(2, "0") + ":" + String(d.M).padStart(2, "0") : "");
      }
      // SSF needs symbols such as £ to be in quotes.
      return clean(SSF.format(String(fmt || code).replace(/"[^"]*"|\[[^\]]*\]|\\.|[^\x00-\x7F]+/g, (m) => (m.charCodeAt(0) > 127 ? '"' + m + '"' : m)), n, { date1904: d1904 }));
    } catch (e) { return plain(); }
  }
  // Drops empty rows and columns and keeps within the size limits.
  function addTable(out, name, rows) {
    rows = rows.filter((r) => r && r.some(Boolean));
    if (!rows.length) return;
    const used = [];
    rows.forEach((r) => r.forEach((v, c) => { if (v) used[c] = true; }));
    const cols = Object.keys(used).map(Number);
    if (rows.length > MAX_ROWS) out.notes.push("Only the first " + MAX_ROWS + " rows of " + name + " were read.");
    if (cols.length > MAX_COLS) out.notes.push("Only the first " + MAX_COLS + " columns of " + name + " were read.");
    out.tables.push({ name: name, rows: rows.slice(0, MAX_ROWS).map((r) => cols.slice(0, MAX_COLS).map((c) => r[c] || "")) });
  }
  async function readXlsx(file, out, progress) {
    const o = await open(file, "xlsx"), SSF = await loadScript("../file-to-pdf/vendor/ssf.js", "SSF");
    const wb = await o.xml(o.main), rel = await o.rels(o.main), part = async (end) => { const r = o.byType(rel, end); return r && !r.external ? o.xml(r.target) : null; };
    const richText = (e) => (e ? [...e.children].map((c) => (c.localName === "t" ? c.textContent : c.localName === "r" ? (X.kid(c, "t") || {}).textContent || "" : "")).join("") : "");
    const shared = X.kids(await part("sharedStrings"), "si").map((e) => clean(richText(e)));
    const styles = await part("styles"), codes = {};
    for (const f of X.kids(X.kid(styles, "numFmts"), "numFmt")) codes[X.at(f, "numFmtId")] = X.at(f, "formatCode");
    const formats = X.kids(X.kid(styles, "cellXfs"), "xf").map((f) => { const id = Number(X.at(f, "numFmtId")) || 0; return codes[id] ?? id; });
    const d1904 = X.flag(X.kid(wb, "workbookPr"), "date1904");
    const all = X.kids(X.kid(wb, "sheets"), "sheet").map((e) => Object.assign({ name: clean(X.at(e, "name")), hide: /hidden/i.test(X.at(e, "state") || "") }, rel.get(X.rid(e))));
    const sheets = all.filter((s) => !s.hide && s.target && o.has(s.target) && /\/worksheet$/.test(s.type));
    for (let i = 0; i < sheets.length; i++) {
      const rows = [];
      for (const row of X.kids(X.kid(await o.xml(sheets[i].target), "sheetData"), "row")) {
        const cells = []; let col = -1;
        for (const c of X.kids(row, "c")) {
          const ref = /^[A-Z]+/.exec(X.at(c, "r") || "");
          col = ref ? [...ref[0]].reduce((n, ch) => n * 26 + ch.charCodeAt(0) - 64, 0) - 1 : col + 1;
          if (col > 16383) break;
          const t = X.at(c, "t") || "n", v = (X.kid(c, "v") || {}).textContent;
          let text = "";
          if (t === "inlineStr") text = clean(richText(X.kid(c, "is")));
          else if (v != null && v !== "") {
            if (t === "s") text = shared[Number(v)] || "";
            else if (t === "b") text = v === "1" ? "TRUE" : "FALSE";
            else if (t === "n" && Number.isFinite(Number(v))) text = cellNumber(SSF, Number(v), formats[Number(X.at(c, "s")) || 0] ?? 0, d1904);
            else text = clean(t === "d" ? v.replace(/T00:00(:00(\.0+)?)?Z?$/, "") : v);
          }
          if (text) cells[col] = text;
        }
        if (cells.length) rows.push(cells);
      }
      addTable(out, sheets[i].name, rows);
      o.cx.delete(sheets[i].target); progress((i + 1) / sheets.length);
    }
    const hid = all.filter((s) => s.hide).length;
    if (hid) out.notes.push(plural(hid, "hidden sheet") + (hid === 1 ? " was" : " were") + " left out.");
  }

  /* ---------- 4. CSV, text and Markdown ---------- */
  // The text of a plain file: UTF-8, UTF-16 or the older Windows encoding. Anything that is not text is refused.
  async function textOf(file) {
    const b = new Uint8Array(await file.arrayBuffer()), bad = () => damaged("a text file");
    const start = String.fromCharCode(...b.subarray(0, 8));
    if (/^(%PDF-|PK\x03\x04|\x89PNG|GIF8|\xFF\xD8\xFF|\xD0\xCF\x11\xE0|Rar!|\x1F\x8B)/.test(start)) throw bad();
    let enc = b[0] === 0xFF && b[1] === 0xFE ? "utf-16le" : b[0] === 0xFE && b[1] === 0xFF ? "utf-16be" : "";
    if (!enc) {   // UTF-16 without its marker has a zero in every other place
      let even = 0, odd = 0; const n = Math.min(b.length, 2000);
      for (let i = 0; i < n; i++) if (!b[i]) { if (i % 2) odd++; else even++; }
      if (odd > n * 0.3 && !even) enc = "utf-16le"; else if (even > n * 0.3 && !odd) enc = "utf-16be";
    }
    let text;
    if (enc) text = new TextDecoder(enc).decode(b);
    else try { text = new TextDecoder("utf-8", { fatal: true }).decode(b); } catch (e) { text = new TextDecoder("windows-1252").decode(b); }
    text = text.replace(/^\uFEFF/, "").replace(/\r\n?/g, "\n");
    const odd = (text.match(/[\u0000-\u0008\u000E-\u001A\u001C-\u001F]/g) || []).length;
    if (text.includes("\u0000") || odd > 2 + text.length * 0.005) throw bad();
    if (!text.trim()) throw emptyFile();
    return text;
  }

  async function readCsv(file, out, progress) {
    let text = await textOf(file), delimiter = "", m;
    while ((m = /^#[a-z][a-z ]*:([^\n]*)(\n|$)/i.exec(text))) {   // Anki puts settings like "#separator:Comma" at the top
      const s = /^#separator:\s*([^\n]*?)\s*(\n|$)/i.exec(m[0]);
      if (s) delimiter = { comma: ",", semicolon: ";", tab: "\t", pipe: "|", colon: ":", space: " " }[s[1].toLowerCase()] || (s[1].length === 1 ? s[1] : "");
      text = text.slice(m[0].length);
    }
    const Papa = await loadScript("../file-to-pdf/vendor/papaparse.min.js", "Papa");
    const found = Papa.parse(text, { delimiter: delimiter, delimitersToGuess: [",", "\t", ";", "|"], skipEmptyLines: "greedy" });
    addTable(out, out.title, found.data.map((r) => r.map(clean)));
    progress(1);
  }

  function readTxt(text, title) {
    const blocks = [];
    for (const chunk of text.split(/\n[ \t]*\n/)) {
      const lines = chunk.split("\n").map((l) => l.trim()).filter(Boolean);
      if (!lines.length) continue;
      // Long lines that are not list-like are one paragraph wrapped by hand. Otherwise each line stands alone.
      const listy = lines.filter((l) => BULLET.test(l) || PAIR.test(l)).length * 2 >= lines.length;
      const wrapped = !listy && lines.slice(0, -1).every((l) => l.length >= 40);
      for (const l of wrapped ? [lines.reduce(join, "")] : lines) {
        const mark = BULLET.exec(l), s = clean(mark ? l.slice(mark[0].length) : l);
        if (s) blocks.push(block(mark ? "li" : "p", s));
      }
    }
    return blocks.length ? [{ title: title, blocks: blocks }] : [];
  }

  // Takes the Markdown marks out of one piece of text. Code is set aside first so that it is kept as written.
  function inline(s) {
    const kept = [], keep = (t) => "\uE000" + (kept.push(t) - 1) + "\uE001";
    s = s.replace(/[\uE000\uE001]/g, "").replace(/(`+)([^`]|[^`][\s\S]*?[^`])\1(?!`)/g, (_, q, code) => keep(code.trim()))
      .replace(/\\([\\`*_{}\[\]()#+\-.!|<>~])/g, (_, c) => keep(c))
      .replace(/!\[([^\[\]]{0,300})\]\([^()\s]{0,2000}(?:\([^()]{0,300}\))?[^()]{0,300}\)/g, "$1")
      .replace(/\[([^\[\]]{0,500})\](?:\([^()]{0,2000}(?:\([^()]{0,300}\)[^()]{0,300})?\)|\[[^\[\]]{0,200}\])/g, "$1")
      .replace(/<((?:https?:|mailto:)[^<>\s]{1,2000})>/g, "$1").replace(/<!--[\s\S]*?-->/g, "").replace(/<\/?[a-z][^<>]{0,300}>/gi, "")
      .replace(/(\*\*|__|~~)(?=\S)([\s\S]*?\S)\1/g, "$2").replace(/\*(?=\S)([^*]*[^\s*])\*/g, "$1").replace(/(^|[^\p{L}\p{N}])_(?=\S)([^_]*[^\s_])_(?![\p{L}\p{N}])/gu, "$1$2")
      .replace(/&(amp|lt|gt|quot|#39|nbsp);/g, (_, e) => ({ amp: "&", lt: "<", gt: ">", quot: '"', "#39": "'", nbsp: " " })[e]);
    return clean(s.replace(/\uE000(\d+)\uE001/g, (_, i) => kept[i]));
  }
  function readMd(text, title) {
    const lines = text.replace(/^---\n[\s\S]*?\n(---|\.\.\.)[ \t]*(\n|$)/, "").split("\n"), blocks = [];
    let open = null, fence = "";   // "open" is the paragraph or list item still being collected
    const done = () => {
      if (open) {
        const bold = /^(\*\*|__)(?=\S)([\s\S]*?\S)\1/.exec(open.raw), s = inline(open.raw);
        if (s) blocks.push(block(open.t, s, bold ? inline(bold[2]) : ""));
        open = null;
      }
    };
    const cells = (l) => l.trim().replace(/^\|/, "").replace(/(^|[^\\])\|$/, "$1").split(/(?<!\\)\|/).map(inline);
    const isRule = (l) => l != null && l.includes("-") && /^[\s|:-]+$/.test(l) && l.includes("|");
    const heading = (t, level) => { const s = inline(t); if (s) blocks.push({ t: "h", text: s, level: level }); };
    for (let i = 0; i < lines.length; i++) {
      const raw = lines[i], l = raw.trim(), f = /^(```+|~~~+)/.exec(l);
      if (fence) { if (f && f[1][0] === fence[0] && f[1].length >= fence.length) fence = ""; else if (clean(l)) blocks.push({ t: "p", text: clean(l) }); continue; }
      let m;
      if (f) { done(); fence = f[1]; }
      else if (!l) done();
      else if ((m = /^(#{1,6})\s+(.*)$/.exec(l))) { done(); heading(m[2].replace(/(^|\s)#+$/, ""), m[1].length); }
      else if (open && open.t === "p" && /^(=+|-+)$/.test(l)) { const t = open.raw; open = null; heading(t, l[0] === "=" ? 1 : 2); }
      else if (l.includes("|") && isRule(lines[i + 1])) {
        done(); blocks.push({ t: "row", cells: cells(l), head: true });
        for (i += 2; i < lines.length && lines[i].includes("|") && lines[i].trim(); i++) if (!isRule(lines[i])) blocks.push({ t: "row", cells: cells(lines[i]) });
        i--;
      } else if (/^([-*_])(\s*\1){2,}$/.test(l)) done();
      else if (/^\[[^\]]{1,200}\]:\s*\S/.test(l)) done();
      else if ((m = /^(?:[-*+]|\d{1,3}[.)])\s+(?:\[[ xX]\]\s+)?(.*)$/.exec(l))) { done(); open = { t: "li", raw: m[1] }; }
      else {
        const s = l.replace(/^(>\s?)+/, "");
        if (!s) { done(); continue; }
        const own = PAIR.test(s.replace(/\*\*|__/g, "")) || /^(\*\*|__)/.test(s);
        if (open && !own && !/(\\| {2})$/.test(lines[i - 1])) open.raw = join(open.raw, s);
        else { done(); open = { t: "p", raw: s.replace(/\\$/, "") }; }
      }
    }
    done();
    return split(blocks, title);
  }

  /* ---------- 5. read() ---------- */
  const READERS = {
    pdf: readPdf, docx: readDocx, pptx: readPptx, xlsx: readXlsx, csv: readCsv,
    txt: async (file, out, progress) => { out.sections = readTxt(await textOf(file), out.title); progress(1); },
    md: async (file, out, progress) => { out.sections = readMd(await textOf(file), out.title); progress(1); },
  };
  async function read(file, options) {
    const name = String((file && file.name) || ""), ext = (/\.([^.]+)$/.exec(name) || [, ""])[1].toLowerCase();
    const kind = ext === "markdown" ? "md" : ext, old = { doc: ["Word", "docx"], ppt: ["PowerPoint", "pptx"], xls: ["Excel", "xlsx"] }[ext];
    if (old) throw fail("type", "This is an old " + old[0] + " file. Open it in " + old[0] + ", choose File, Save As, save it as ." + old[1] + " and try again.");
    if (!Object.prototype.hasOwnProperty.call(READERS, kind)) throw fail("type", "This kind of file cannot be read. Choose a PDF, Word, PowerPoint, Excel, CSV, text or Markdown file.");
    if (file.size > MAX_MB * MB) throw fail("size", "This file is bigger than " + MAX_MB + " MB. Choose a smaller file, or split it into parts.");
    if (!file.size) throw emptyFile();
    let last = 0;
    const tell = options && options.progress;
    const progress = (f) => { last = Math.min(1, Math.max(last, f)); if (tell) try { tell(last); } catch (e) { /* the page's own problem */ } };
    const out = { title: clean(name.replace(/\.[^.]+$/, "")) || "Notes", sections: [], tables: [], notes: [] };
    try { await READERS[kind](file, out, progress); } catch (e) {
      if (e && e.friendly) throw e;
      console.warn("FlashRead:", e);
      throw damaged({ pdf: "a PDF", docx: "a Word file", pptx: "a PowerPoint file", xlsx: "an Excel file" }[kind] || "a text file");
    }
    if (!out.tables.length && !out.sections.some((s) => s.blocks.length)) throw emptyFile();
    progress(1);
    return { name: name, kind: kind, sections: out.sections, tables: out.tables, notes: out.notes };
  }

  window.FlashRead = { ACCEPT: ACCEPT, MAX_MB: MAX_MB, read: read };
})();
