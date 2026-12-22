/* E-book Converter, part 2: making the new file (tools/ebook-converter.html).
   EbookWrite.make(kind, book, options, onProgress) resolves to the bytes of an EPUB, MOBI, PDF, FB2, TXT or HTML file.
   The book comes from js/ebook-read.js. Everything is written here in plain JavaScript, except the PDF, which uses pdf-lib.
   - EPUB: EPUB 3 with an EPUB 2 contents file as well, so old e-readers can open it.
   - MOBI: the classic Kindle format (MOBI 6) with PalmDOC compression, a contents page, links and a cover.
   - PDF: Times text laid out on pages with bookmarks. pdf-lib's built-in fonts only have Western letters, so words in other
     alphabets are drawn by the browser and placed on the page as a sharp black picture (one 1-bit picture per page). */
(function () {
  "use strict";
  var breathe = window.EbookRead.breathe, redraw = window.EbookRead.redraw, tidy = window.EbookRead.tidy, CJK = window.EbookRead.CJK;
  var utf8 = new TextEncoder();

  function esc(s) { return String(s).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\ufffe\uffff]/g, "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function join(list) {
    var out = new Uint8Array(list.reduce(function (n, b) { return n + b.length; }, 0)), at = 0;
    list.forEach(function (b) { out.set(b, at); at += b.length; });
    return out;
  }
  function uuid() {
    var b = crypto.getRandomValues(new Uint8Array(16)); b[6] = b[6] & 15 | 64; b[8] = b[8] & 63 | 128;
    return Array.prototype.map.call(b, function (x) { return (x + 256).toString(16).slice(1); }).join("").replace(/(.{8})(.{4})(.{4})(.{4})(.{12})/, "$1-$2-$3-$4-$5");
  }
  function ext(type) { return { "image/jpeg": "jpg", "image/png": "png", "image/gif": "gif" }[type]; }

  // Writes a cleaned page as XHTML text. image(key, alt) and link(href) give the text for pictures and links; id(id) for places.
  function markup(node, w) {
    var s = "";
    for (var n = node.firstChild; n; n = n.nextSibling) {
      if (n.nodeType === 3) { s += esc(n.data); continue; }
      var t = n.localName, attrs = "";
      if (n.id) { attrs += ' id="' + n.id + '"'; }
      if (t === "img") { s += w.image(n.getAttribute("src"), n.getAttribute("alt") || "", attrs); continue; }
      if (t === "a") { attrs += ' href="' + esc(w.link(n.getAttribute("href"))) + '"'; }
      ["colspan", "rowspan", "start", "style"].forEach(function (a) { if (n.getAttribute(a)) { attrs += " " + a + '="' + esc(n.getAttribute(a)) + '"'; } });
      s += t === "br" || t === "hr" ? "<" + t + attrs + "/>" : "<" + t + attrs + ">" + markup(n, w) + "</" + t + ">";
    }
    return s;
  }

  // Which chapters go in the contents list: all of them, unless some have real names (then only those)
  function contents(book) {
    var named = book.chapters.filter(function (c) { return !c.untitled; });
    return named.length ? named : book.chapters;
  }

  // ---------- EPUB ----------
  var CRC = new Uint32Array(256).map(function (x, n) { for (var k = 0; k < 8; k++) { n = n & 1 ? 0xedb88320 ^ n >>> 1 : n >>> 1; } return n; });
  function crc32(b) { var c = 0xffffffff; for (var i = 0; i < b.length; i++) { c = CRC[(c ^ b[i]) & 255] ^ c >>> 8; } return (c ^ 0xffffffff) >>> 0; }

  async function zip(entries) {   // [{ name, bytes, plain }]: plain files are stored without squeezing them
    var parts = [], dir = [], at = 0;
    for (var i = 0; i < entries.length; i++) {
      var e = entries[i], name = utf8.encode(e.name), crc = crc32(e.bytes), data = e.bytes, how = 0;
      if (!e.plain) { data = new Uint8Array(await new Response(new Blob([e.bytes]).stream().pipeThrough(new CompressionStream("deflate-raw"))).arrayBuffer()); how = 8; }
      var common = new DataView(new ArrayBuffer(26));
      [[0, 20], [2, 0], [4, how], [6, 0], [8, 0x5a21]].forEach(function (x) { common.setUint16(x[0], x[1], true); });   // a fixed date: 1 January 2025
      common.setUint32(10, crc, true); common.setUint32(14, data.length, true); common.setUint32(18, e.bytes.length, true); common.setUint16(22, name.length, true);
      var c = new Uint8Array(common.buffer), tail = new DataView(new ArrayBuffer(14));
      tail.setUint32(10, at, true);
      parts.push(new Uint8Array([0x50, 0x4b, 3, 4]), c, name, data);
      dir.push(new Uint8Array([0x50, 0x4b, 1, 2, 20, 0]), c, new Uint8Array(tail.buffer), name);
      at += 30 + name.length + data.length;
    }
    var d = join(dir), end = new DataView(new ArrayBuffer(22));
    end.setUint32(0, 0x06054b50, true); end.setUint16(8, entries.length, true); end.setUint16(10, entries.length, true); end.setUint32(12, d.length, true); end.setUint32(16, at, true);
    return join(parts.concat([d, new Uint8Array(end.buffer)]));
  }

  var CSS = "body { margin: 0 5%; line-height: 1.5; }\nh1, h2, h3, h4 { line-height: 1.25; margin: 1.2em 0 0.6em; }\np { margin: 0 0 0.7em; }\nimg { max-width: 100%; height: auto; }\n" +
    "blockquote { margin: 0.8em 1.5em; }\npre { white-space: pre-wrap; }\ntable { border-collapse: collapse; }\ntd, th { border: 1px solid #888; padding: 0.2em 0.5em; }\n.cover { text-align: center; margin: 0; }\n";

  // EPUB is strict about which tags may sit inside which, so loose text beside blocks is wrapped and lists hold only list items
  function strict(body) {
    var BLOCKS = /^(p|h\d|div|ul|ol|dl|blockquote|pre|table|hr)$/;
    body.querySelectorAll("p,h1,h2,h3,h4,h5,h6,span").forEach(function (p) {
      if (Array.prototype.some.call(p.querySelectorAll("*"), function (c) { return BLOCKS.test(c.localName); })) { swap(p, "div"); }
    });
    body.querySelectorAll("ul,ol").forEach(function (l) {
      Array.prototype.slice.call(l.childNodes).forEach(function (c) {
        if (c.localName === "li") { return; }
        if (c.nodeType === 3 && !c.data.trim()) { c.remove(); return; }
        var li = l.ownerDocument.createElement("li"); l.replaceChild(li, c); li.appendChild(c);
      });
      if (!l.children.length) { l.remove(); }
    });
    body.querySelectorAll("li").forEach(function (li) { if (!/^(ul|ol)$/.test(li.parentNode.localName)) { swap(li, "div"); } });
    body.querySelectorAll("dl").forEach(function (dl) {
      var bad = Array.prototype.some.call(dl.childNodes, function (c) { return c.nodeType === 3 ? c.data.trim() : !/^d[td]$/.test(c.localName); });
      if (bad || !dl.querySelector("dt") || !dl.querySelector("dd") || dl.firstElementChild.localName === "dd" || dl.lastElementChild.localName === "dt") { dl.querySelectorAll("dt,dd").forEach(function (d) { swap(d, "div"); }); swap(dl, "div"); }
    });
    body.querySelectorAll("dt,dd").forEach(function (d) { if (d.parentNode.localName !== "dl") { swap(d, "div"); } });
    body.querySelectorAll("tr,td,th,thead,tbody,tfoot,caption").forEach(function (t) { if (!t.closest("table")) { swap(t, "div"); } });
    body.querySelectorAll("table").forEach(function (t) { if (!t.querySelector("tr")) { swap(t, "div"); } });
    body.querySelectorAll("a a").forEach(function (a) { a.replaceWith.apply(a, Array.prototype.slice.call(a.childNodes)); });
    body.querySelectorAll("rt,rp").forEach(function (r) { if (r.parentNode.localName !== "ruby") { swap(r, "span"); } });
    body.querySelectorAll("ruby").forEach(function (r) { if (!r.querySelector("rt")) { swap(r, "span"); } });
    function swap(el, name) { var n = el.ownerDocument.createElement(name); if (el.id) { n.id = el.id; } while (el.firstChild) { n.appendChild(el.firstChild); } el.replaceWith(n); return n; }
  }

  async function makeEpub(book, o, progress) {
    var id = "urn:uuid:" + uuid(), where = {}, files = [], man = [], spine = [], toc = contents(book), lang = esc(book.lang);
    book.chapters.forEach(function (c, i) {
      c.file = "chapter-" + String(i + 1).padStart(3, "0") + ".xhtml";
      where[c.id] = c.file;
      strict(c.body);
      c.body.querySelectorAll("[id]").forEach(function (el) { where[el.id] = c.file + "#" + el.id; });
    });
    function page(title, inner, extra) {
      return utf8.encode('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="' + lang + '" xml:lang="' + lang + '">\n<head><title>' +
        esc(title) + '</title><link rel="stylesheet" type="text/css" href="style.css"/></head>\n<body' + (extra || "") + ">\n" + inner + "\n</body>\n</html>\n");
    }
    function add(name, type, bytes, itemId, props, plain) {
      files.push({ name: "OEBPS/" + name, bytes: bytes, plain: plain });
      man.push('<item id="' + itemId + '" href="' + name + '" media-type="' + type + '"' + (props ? ' properties="' + props + '"' : "") + "/>");
    }
    var used = usedImages(book);
    used.forEach(function (key) { var im = book.images[key]; add("images/" + key + "." + ext(im.type), im.type, im.bytes, key, key === book.cover ? "cover-image" : "", true); });
    if (book.cover) {
      add("cover.xhtml", "application/xhtml+xml", page("Cover", '<div class="cover"><img src="images/' + book.cover + "." + ext(book.images[book.cover].type) + '" alt="Cover"/></div>'), "cover-page");
      spine.push('<itemref idref="cover-page"/>');
    }
    for (var i = 0; i < book.chapters.length; i++) {
      var c = book.chapters[i];
      var inner = markup(c.body, {
        image: function (k, alt, a) { return "<img" + a + ' src="images/' + k + "." + ext(book.images[k].type) + '" alt="' + esc(alt) + '"/>'; },
        link: function (h) { return h[0] === "#" ? where[h.slice(1)] || c.file : h; }
      });
      add(c.file, "application/xhtml+xml", page(c.title, "<div>" + inner + "</div>"), "ch" + (i + 1));
      spine.push('<itemref idref="ch' + (i + 1) + '"/>');
      progress(0.6 * (i + 1) / book.chapters.length, "Writing chapter " + (i + 1) + " of " + book.chapters.length);
      await breathe();
    }
    add("nav.xhtml", "application/xhtml+xml", page("Contents", '<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>' + toc.map(function (c) { return '<li><a href="' + c.file + '">' + esc(c.title) + "</a></li>"; }).join("") + "</ol></nav>"), "nav", "nav");
    add("toc.ncx", "application/x-dtbncx+xml", utf8.encode('<?xml version="1.0" encoding="utf-8"?>\n<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head><meta name="dtb:uid" content="' + id + '"/></head><docTitle><text>' + esc(book.title) + "</text></docTitle><navMap>" +
      toc.map(function (c, n) { return '<navPoint id="np' + (n + 1) + '" playOrder="' + (n + 1) + '"><navLabel><text>' + esc(c.title) + '</text></navLabel><content src="' + c.file + '"/></navPoint>'; }).join("") + "</navMap></ncx>"), "ncx");
    add("style.css", "text/css", utf8.encode(CSS), "css");
    var opf = '<?xml version="1.0" encoding="utf-8"?>\n<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="' + lang + '">\n<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">\n<dc:identifier id="uid">' + id +
      "</dc:identifier>\n<dc:title>" + esc(book.title) + "</dc:title>\n<dc:language>" + lang + "</dc:language>\n" + (book.author ? "<dc:creator>" + esc(book.author) + "</dc:creator>\n" : "") +
      '<meta property="dcterms:modified">' + new Date().toISOString().slice(0, 19) + "Z</meta>\n" + (book.cover ? '<meta name="cover" content="' + book.cover + '"/>\n' : "") + "</metadata>\n<manifest>\n" + man.join("\n") + '\n</manifest>\n<spine toc="ncx">\n' + spine.join("\n") + "\n</spine>\n</package>\n";
    progress(0.7, "Packing the EPUB file");
    return zip([{ name: "mimetype", bytes: utf8.encode("application/epub+zip"), plain: true },
      { name: "META-INF/container.xml", bytes: utf8.encode('<?xml version="1.0"?>\n<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>\n') },
      { name: "OEBPS/content.opf", bytes: utf8.encode(opf) }].concat(files));
  }

  function usedImages(book) {
    var seen = {}, list = [];
    function see(k) { if (k && book.images[k] && !seen[k]) { seen[k] = 1; list.push(k); } }
    see(book.cover);
    book.chapters.forEach(function (c) { c.body.querySelectorAll("img").forEach(function (im) { see(im.getAttribute("src")); }); });
    return list;
  }

  // ---------- MOBI ----------
  // PalmDOC compression of one block of up to 4096 bytes: repeats become (distance, length) pairs, "space + letter" becomes one byte
  function palmdoc(b) {
    var out = [], heads = new Map(), i = 0, n = b.length;
    function remember(p) { if (p + 2 < n) { var k = b[p] << 16 | b[p + 1] << 8 | b[p + 2], l = heads.get(k); if (l) { l.push(p); } else { heads.set(k, [p]); } } }
    while (i < n) {
      var best = 0, dist = 0;
      if (i + 2 < n && i) {
        var l = heads.get(b[i] << 16 | b[i + 1] << 8 | b[i + 2]);
        for (var q = l ? l.length - 1 : -1, tries = 0; q >= 0 && i - l[q] <= 2047 && tries < 40; q--, tries++) {
          var len = 3; while (len < 10 && i + len < n && b[l[q] + len] === b[i + len]) { len++; }
          if (len > best) { best = len; dist = i - l[q]; if (len === 10) { break; } }
        }
      }
      if (best) { var m = 0x8000 | dist << 3 | best - 3; out.push(m >> 8, m & 255); while (best--) { remember(i++); } continue; }
      var c = b[i];
      if (c === 32 && i + 1 < n && b[i + 1] >= 0x40 && b[i + 1] < 0x80) { out.push(b[i + 1] ^ 0x80); remember(i++); remember(i++); continue; }
      if (c === 0 || (c >= 9 && c < 0x80)) { out.push(c); remember(i++); continue; }
      var from = i; while (i < n && i - from < 8 && (b[i] > 0 && b[i] < 9 || b[i] >= 0x80)) { remember(i++); }   // bytes that need a warning before them
      out.push(i - from); for (var z = from; z < i; z++) { out.push(b[z]); }
    }
    return new Uint8Array(out);
  }

  var LCID = { en: 9, fr: 12, de: 7, es: 10, it: 16, pt: 22, nl: 19, zh: 4, ja: 17, ko: 18, ru: 25, pl: 21, sv: 29, da: 6, no: 20, nb: 20, fi: 11, cs: 5, el: 8, hu: 14, tr: 31, ar: 1, he: 13, uk: 34, ro: 24, vi: 42 };

  async function makeMobi(book, o, progress) {
    var used = usedImages(book), number = {};
    used.forEach(function (k, i) { number[k] = String(i + 1).padStart(5, "0"); });
    // The text is one long HTML page. A link gives the byte position of the place it points to, so positions are filled in at the end.
    var chunks = [], size = 0, spots = {}, links = [];
    function put(s) { var b = utf8.encode(s); chunks.push(b); size += b.length; }
    function link(id) { links.push({ chunk: chunks.length, id: id }); put("0000000000"); }
    function walk(node) {
      for (var n = node.firstChild; n; n = n.nextSibling) {
        if (n.nodeType === 3) { put(esc(n.data)); continue; }
        var t = n.localName;
        if (n.id) { spots[n.id] = size; }
        if (t === "img") { if (number[n.getAttribute("src")]) { put('<img recindex="' + number[n.getAttribute("src")] + '" alt="' + esc(n.getAttribute("alt") || "") + '" />'); } continue; }
        if (t === "br" || t === "hr") { put("<" + t + "/>"); continue; }
        if (t === "a") {
          var h = n.getAttribute("href");
          if (h[0] === "#") { put("<a filepos="); link(h.slice(1)); put(" >"); } else { put('<a href="' + esc(h) + '">'); }
          walk(n); put("</a>"); continue;
        }
        if (t === "pre") {   // old Kindles ignore <pre>: keep its spaces and line breaks by hand
          put("<p width=\"0\"><tt>" + esc(n.textContent).replace(/\t/g, "    ").replace(/ {2}/g, "\u00a0 ").replace(/\n/g, "<br/>") + "</tt></p>"); continue;
        }
        var name = { code: "tt", span: "", ruby: "", rt: "small", rp: "" }[t], align = (/text-align: (\w+)/.exec(n.getAttribute("style") || "") || [])[1];
        if (name === undefined) { name = t; }
        if (name) { put("<" + name + (align ? ' align="' + align + '"' : "") + (n.getAttribute("colspan") ? ' colspan="' + n.getAttribute("colspan") + '"' : "") + (n.getAttribute("rowspan") ? ' rowspan="' + n.getAttribute("rowspan") + '"' : "") + ">"); }
        walk(n);
        if (name) { put("</" + name + ">"); }
      }
    }
    put('<html><head><guide><reference type="toc" title="Contents" filepos='); link("contents"); put(" /></guide></head><body>");
    spots.contents = size;
    put('<h2 align="center">' + esc(book.title) + "</h2>" + (book.author ? '<p align="center">' + esc(book.author) + "</p>" : "") + "<h3>Contents</h3>");
    contents(book).forEach(function (c) { put('<p width="0"><a filepos='); link(c.id); put(" >" + esc(c.title) + "</a></p>"); });
    for (var i = 0; i < book.chapters.length; i++) {
      put("<mbp:pagebreak/>");
      spots[book.chapters[i].id] = size;
      walk(book.chapters[i].body);
      progress(0.3 * (i + 1) / book.chapters.length, "Writing chapter " + (i + 1) + " of " + book.chapters.length);
      await breathe();
    }
    put("</body></html>");
    links.forEach(function (l) { chunks[l.chunk] = utf8.encode(String(spots[l.id] || 0).padStart(10, "0")); });
    var text = join(chunks), records = [null], at;
    for (at = 0; at < text.length; at += 4096) {
      var block = text.subarray(at, at + 4096), more = 0;
      while (at + 4096 + more < text.length && (text[at + 4096 + more] & 0xc0) === 0x80) { more++; }   // a letter cut in half: its last bytes go after the block
      records.push(join([palmdoc(block), text.subarray(at + 4096, at + 4096 + more), new Uint8Array([more])]));
      progress(0.3 + 0.6 * at / text.length, "Squeezing the text");
      await breathe();
    }
    var textRecords = records.length - 1, firstImage = records.length;
    used.forEach(function (k) { records.push(book.images[k].bytes); });
    var lastContent = records.length - 1;
    function ints() { var v = new DataView(new ArrayBuffer(arguments.length * 4)); Array.prototype.forEach.call(arguments, function (x, i) { v.setUint32(i * 4, x); }); return new Uint8Array(v.buffer); }
    var flis = records.push(join([utf8.encode("FLIS"), ints(8, 0x00410000, 0, 0xffffffff, 0x00010003, 3, 1, 0xffffffff)])) - 1;
    var fcis = records.push(join([utf8.encode("FCIS"), ints(20, 16, 1, 0, text.length, 0, 32, 8, 0x00010001, 0)])) - 1;
    records.push(new Uint8Array([0xe9, 0x8e, 0x0d, 0x0a]));

    // Record 0: what the file holds, then the book's details (EXTH) and its full title
    var details = [];
    function detail(type, data) { details.push(ints(type, data.length + 8), data); }
    if (book.author) { detail(100, utf8.encode(book.author)); }
    detail(113, utf8.encode(uuid())); detail(501, utf8.encode("EBOK")); detail(503, utf8.encode(book.title)); detail(524, utf8.encode(book.lang));
    if (book.cover) { detail(201, ints(0)); detail(202, ints(0)); detail(203, ints(0)); }
    var body = join(details), pad = (4 - body.length % 4) % 4;
    var exth = join([utf8.encode("EXTH"), ints(12 + body.length, details.length / 2), body, new Uint8Array(pad)]), title = utf8.encode(book.title);
    var h = new DataView(new ArrayBuffer(248));
    h.setUint16(0, 2); h.setUint32(4, text.length); h.setUint16(8, textRecords); h.setUint16(10, 4096);
    new Uint8Array(h.buffer).set(utf8.encode("MOBI"), 16);
    for (at = 40; at < 80; at += 4) { h.setUint32(at, 0xffffffff); }
    var stamp = crypto.getRandomValues(new Uint32Array(1))[0];
    [[20, 232], [24, 2], [28, 65001], [32, stamp], [36, 6], [80, textRecords + 1], [84, 248 + exth.length], [88, title.length], [92, LCID[book.lang.slice(0, 2).toLowerCase()] || 9], [104, 6], [108, firstImage], [128, 0x50],
      [164, 0xffffffff], [168, 0xffffffff], [172, 0xffffffff], [196, 1], [200, fcis], [204, 1], [208, flis], [212, 1], [224, 0xffffffff], [232, 0xffffffff], [236, 0xffffffff], [240, 1], [244, 0xffffffff]].forEach(function (x) { h.setUint32(x[0], x[1]); });
    h.setUint16(192, 1); h.setUint16(194, lastContent);
    records[0] = join([new Uint8Array(h.buffer), exth, title, new Uint8Array(4 - title.length % 4 + 4)]);

    // The file: a Palm database, which is a list of where each record starts and then the records
    var n = records.length, head = new DataView(new ArrayBuffer(78 + n * 8 + 2)), now = Math.floor(Date.now() / 1000) + 2082844800, pos = head.byteLength;
    if (n > 65000) { throw new Error("This book is too big for a MOBI file. Choose EPUB instead."); }
    new Uint8Array(head.buffer).set(utf8.encode(book.title.normalize("NFD").replace(/[^A-Za-z0-9]+/g, "_").slice(0, 31) || "book"), 0);
    head.setUint32(36, now); head.setUint32(40, now);
    new Uint8Array(head.buffer).set(utf8.encode("BOOKMOBI"), 60);
    head.setUint32(68, 2 * n - 1); head.setUint16(76, n);
    records.forEach(function (r, k) { head.setUint32(78 + k * 8, pos); head.setUint32(82 + k * 8, 2 * k); pos += r.length; });
    return join([new Uint8Array(head.buffer)].concat(records));
  }

  // ---------- a chapter as a simple list of blocks (for PDF, FB2 and TXT) ----------
  // { type: p, h, pre, img, hr or table; level; indent; quote; mark ("1." or a bullet); align; ids; runs }. A run is { t, b, i, u, s, mono, sup, sub, link } or { br: true }.
  function flatten(body) {
    var blocks = [], now = null, ids = [];
    function close() { if (now && (now.runs.some(function (r) { return r.t && r.t.trim(); }))) { blocks.push(now); } else if (now) { ids = now.ids.concat(ids); } now = null; }
    function openBlock(ctx, type, level) { if (!now) { now = { type: type || ctx.type || "p", level: level || ctx.level || 0, indent: ctx.indent, quote: ctx.quote, align: ctx.align, mark: ctx.item ? ctx.item.mark : "", ids: ids, runs: [] }; ids = []; if (ctx.item) { ctx.item.mark = ""; } } return now; }
    function walk(node, ctx, f) {
      for (var n = node.firstChild; n; n = n.nextSibling) {
        if (n.nodeType === 3) { var t = ctx.pre ? n.data : n.data.replace(/[ \t\r\n\f]+/g, " "); if (now || t.trim()) { openBlock(ctx).runs.push(Object.assign({ t: t }, f)); } continue; }
        var tag = n.localName, inline = /^(i|b|u|s|sub|sup|code|a|span|ruby|rt|rp)$/.test(tag);
        if (n.id) { if (now) { now.ids.push(n.id); } else { ids.push(n.id); } }
        if (tag === "br") { if (now) { now.runs.push({ br: true }); } continue; }
        if (tag === "img") { close(); blocks.push({ type: "img", key: n.getAttribute("src"), alt: n.getAttribute("alt") || "", ids: ids, runs: [] }); ids = []; continue; }
        if (inline) {
          var g = Object.assign({}, f);
          if (tag === "code") { g.mono = true; } else if (tag === "a") { g.link = n.getAttribute("href"); } else if (tag === "rt") { g.sup = true; } else if (tag === "rp") { continue; } else if (tag.length < 4 && tag !== "a") { g[tag] = true; }
          walk(n, ctx, g); continue;
        }
        close();
        if (tag === "hr") { blocks.push({ type: "hr", ids: ids, runs: [] }); ids = []; continue; }
        if (tag === "table" && !n.querySelector("table") && !n.querySelector("img")) {
          var rows = Array.prototype.map.call(n.querySelectorAll("tr"), function (tr) {
            return Array.prototype.map.call(tr.children, function (c) { var inner = flatten(c), runs = []; inner.forEach(function (b, i) { if (i) { runs.push({ br: true }); } runs = runs.concat(b.runs); }); return { runs: runs, head: c.localName === "th", span: Number(c.getAttribute("colspan")) || 1 }; });
          }).filter(function (r) { return r.length; });
          if (rows.length) { blocks.push({ type: "table", rows: rows, ids: ids, runs: [] }); ids = []; }
          continue;
        }
        var c = Object.assign({}, ctx), al = /text-align: (\w+)/.exec(n.getAttribute("style") || "");
        if (al) { c.align = al[1]; }
        if (/^h\d$/.test(tag)) { c.type = "h"; c.level = Number(tag[1]); }
        if (tag === "blockquote" || tag === "dd") { c.quote = (c.quote || 0) + 1; }
        if (tag === "pre") { c.type = "pre"; c.pre = true; }
        if (tag === "ul" || tag === "ol") { c.indent = (c.indent || 0) + 1; c.list = { n: Number(n.getAttribute("start")) || 1, ordered: tag === "ol" }; }
        if (tag === "li") { c.item = { mark: c.list && c.list.ordered ? c.list.n++ + "." : "\u2022" }; }
        walk(n, c, tag === "dt" ? Object.assign({}, f, { b: true }) : f);
        close();
      }
    }
    walk(body, { indent: 0, quote: 0 }, {});
    close();
    if (ids.length) { blocks.push({ type: "gap", ids: ids, runs: [] }); }
    return blocks;
  }

  // ---------- TXT ----------
  async function makeTxt(book, o, progress) {
    var out = [book.title.toUpperCase(), book.author, ""];
    function plain(runs) { return runs.map(function (r) { return r.br ? "\n" : r.t; }).join("").replace(/ *\n */g, "\n").trim(); }
    for (var i = 0; i < book.chapters.length; i++) {
      var blocks = flatten(book.chapters[i].body);
      out.push("");
      if (!book.chapters[i].untitled && !(blocks[0] && blocks[0].type === "h")) { out.push("", book.chapters[i].title, ""); }
      blocks.forEach(function (b) {
        var pad = "  ".repeat((b.indent > 1 ? b.indent - 1 : 0) + 2 * (b.quote || 0));
        if (b.type === "h") { out.push("", plain(b.runs), ""); }
        else if (b.type === "pre") { out.push(b.runs.map(function (r) { return r.br ? "\n" : r.t; }).join("").replace(/^\n|\s+$/g, ""), ""); }
        else if (b.type === "hr") { out.push("* * *", ""); }
        else if (b.type === "img") { if (b.alt) { out.push("[Picture: " + b.alt + "]", ""); } }
        else if (b.type === "table") { b.rows.forEach(function (r) { out.push(r.map(function (c) { return plain(c.runs).replace(/\n/g, " "); }).join("\t")); }); out.push(""); }
        else if (b.type === "p") { out.push(pad + (b.mark ? b.mark + " " : "") + plain(b.runs).replace(/\n/g, "\n" + pad)); if (!b.indent) { out.push(""); } }
      });
      progress((i + 1) / book.chapters.length, "Writing chapter " + (i + 1) + " of " + book.chapters.length);
      await breathe();
    }
    return utf8.encode(out.join("\n").replace(/\n{4,}/g, "\n\n\n").trim() + "\n");
  }

  // ---------- HTML ----------
  function base64(b) { var s = ""; for (var i = 0; i < b.length; i += 0x8000) { s += String.fromCharCode.apply(null, b.subarray(i, i + 0x8000)); } return btoa(s); }

  async function makeHtml(book, o, progress) {
    var parts = ['<!DOCTYPE html>\n<html lang="' + esc(book.lang) + '">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>' + esc(book.title) + "</title>\n" +
      (book.author ? '<meta name="author" content="' + esc(book.author) + '">\n' : "") + "<style>\n" + CSS + "body { max-width: 42rem; margin: 0 auto; padding: 1rem; font-family: Georgia, serif; }\nsection { margin-top: 3rem; }\n</style>\n</head>\n<body>\n"];
    var pic = function (k, alt, a) { return "<img" + (a || "") + ' src="data:' + book.images[k].type + ";base64," + base64(book.images[k].bytes) + '" alt="' + esc(alt) + '">'; };
    if (book.cover) { parts.push('<p class="cover">' + pic(book.cover, "Cover") + "</p>\n"); }
    parts.push("<h1>" + esc(book.title) + "</h1>\n" + (book.author ? "<p>" + esc(book.author) + "</p>\n" : "") + "<nav><h2>Contents</h2><ol>" + contents(book).map(function (c) { return '<li><a href="#' + c.id + '">' + esc(c.title) + "</a></li>"; }).join("") + "</ol></nav>\n");
    for (var i = 0; i < book.chapters.length; i++) {
      strict(book.chapters[i].body);
      parts.push('<section id="' + book.chapters[i].id + '">' + markup(book.chapters[i].body, { image: pic, link: function (h) { return h; } }) + "</section>\n");
      progress((i + 1) / book.chapters.length, "Writing chapter " + (i + 1) + " of " + book.chapters.length);
      await breathe();
    }
    parts.push("</body>\n</html>\n");
    return join(parts.map(function (p) { return utf8.encode(p); }));
  }

  // ---------- FB2 ----------
  async function makeFb2(book, o, progress) {
    function runs(list) {
      return list.map(function (r) {
        if (r.br) { return " "; }
        var s = esc(r.t);
        if (r.mono) { s = "<code>" + s + "</code>"; }
        if (r.sup) { s = "<sup>" + s + "</sup>"; } if (r.sub) { s = "<sub>" + s + "</sub>"; }
        if (r.i) { s = "<emphasis>" + s + "</emphasis>"; } if (r.b) { s = "<strong>" + s + "</strong>"; }
        return r.link ? '<a l:href="' + esc(r.link) + '">' + s + "</a>" : s;
      }).join("");
    }
    function lines(b) { var out = [[]]; b.runs.forEach(function (r) { if (r.br) { out.push([]); } else { r.t.split(b.type === "pre" ? "\n" : /$^/).forEach(function (t, i) { if (i) { out.push([]); } out[out.length - 1].push(Object.assign({}, r, { t: t })); }); } }); return out.filter(function (l) { return l.some(function (r) { return r.t.trim(); }); }); }
    var name = book.author.split(/,\s*|\s+and\s+|\s*&\s*/).filter(Boolean).map(function (a) { var w = a.split(" "); return "<author><first-name>" + esc(w.length > 1 ? w.slice(0, -1).join(" ") : "") + "</first-name><last-name>" + esc(w[w.length - 1]) + "</last-name></author>"; }).join("") || "<author><nickname>Unknown</nickname></author>";
    var parts = ['<?xml version="1.0" encoding="utf-8"?>\n<FictionBook xmlns="http://www.gribuser.ru/xml/fictionbook/2.0" xmlns:l="http://www.w3.org/1999/xlink">\n<description><title-info><genre>unrecognised</genre>' + name + "<book-title>" + esc(book.title) + "</book-title>" +
      (book.cover ? '<coverpage><image l:href="#' + book.cover + '"/></coverpage>' : "") + "<lang>" + esc(book.lang) + "</lang></title-info><document-info><author><nickname>Compute Lounge</nickname></author><date>" + new Date().toISOString().slice(0, 10) + "</date><id>" + uuid() + "</id><version>1.0</version></document-info></description>\n<body>\n<title><p>" + esc(book.title) + "</p></title>\n"];
    for (var i = 0; i < book.chapters.length; i++) {
      var c = book.chapters[i], blocks = flatten(c.body), s = '<section id="' + c.id + '">';
      var first = blocks[0] && blocks[0].type === "h" && blocks.length > 1 ? blocks.shift() : null, given = {};
      s += "<title>" + (first ? lines(first).map(function (l) { return "<p>" + runs(l) + "</p>"; }).join("") : "<p>" + esc(c.title) + "</p>") + "</title>";
      var carry = first ? first.ids.slice() : [];
      blocks.forEach(function (b) {
        carry = carry.concat(b.ids).filter(function (x) { return !given[x]; });
        function idAttr() { var x = carry.shift(); if (!x) { return ""; } given[x] = 1; return ' id="' + x + '"'; }
        var body = "";
        if (b.type === "img") { if (book.images[b.key]) { s += "<image" + idAttr() + ' l:href="#' + b.key + '"/>'; } return; }
        if (b.type === "hr") { s += "<empty-line/>"; return; }
        if (b.type === "table") { s += "<table" + idAttr() + ">" + b.rows.map(function (r) { return "<tr>" + r.map(function (x) { var t = x.head ? "th" : "td"; return "<" + t + (x.span > 1 ? ' colspan="' + x.span + '"' : "") + ">" + runs(x.runs) + "</" + t + ">"; }).join("") + "</tr>"; }).join("") + "</table>"; return; }
        lines(b).forEach(function (l, k) {
          var inner = (k === 0 && b.mark ? b.mark + " " : "") + (b.type === "pre" ? "<code>" + esc(l.map(function (r) { return r.t; }).join("")) + "</code>" : runs(l));
          body += b.type === "h" ? "<subtitle" + idAttr() + ">" + inner + "</subtitle>" : "<p" + idAttr() + ">" + inner + "</p>";
        });
        s += b.quote && b.type !== "h" ? "<cite>" + body + "</cite>" : body;
      });
      if (!blocks.length) { s += "<empty-line/>"; }
      parts.push(s + "</section>\n");
      progress((i + 1) / book.chapters.length, "Writing chapter " + (i + 1) + " of " + book.chapters.length);
      await breathe();
    }
    parts.push("</body>\n");
    usedImages(book).forEach(function (k) { parts.push('<binary id="' + k + '" content-type="' + book.images[k].type + '">' + base64(book.images[k].bytes) + "</binary>\n"); });
    parts.push("</FictionBook>\n");
    return join(parts.map(function (p) { return utf8.encode(p); }));
  }

  // ---------- PDF ----------
  var PAPER = { a5: [419.53, 595.28, 42, 10.5], a4: [595.28, 841.89, 64, 11.5], small: [255, 340, 16, 10] };   // width, height, margin and text size in points

  async function makePdf(book, o, progress) {
    var L = window.PDFLib, pdf = await L.PDFDocument.create(), P = PAPER[o.paper] || PAPER.a5, W = P[0], H = P[1], M = P[2], SIZE = P[3];
    var F = L.StandardFonts, fonts = {}, names = { r: F.TimesRoman, b: F.TimesRomanBold, i: F.TimesRomanItalic, bi: F.TimesRomanBoldItalic, m: F.Courier, mb: F.CourierBold };
    for (var k in names) { fonts[k] = await pdf.embedFont(names[k]); }
    var known = new Set(fonts.r.getCharacterSet()), can = {};
    function plain(t) { if (!(t in can)) { can[t] = Array.from(t).every(function (ch) { return known.has(ch.codePointAt(0)); }); } return can[t]; }
    pdf.setTitle(book.title); if (book.author) { pdf.setAuthor(book.author); } pdf.setLanguage(book.lang); pdf.setCreator("Compute Lounge E-book Converter");
    var SCALE = 4, ink = document.createElement("canvas").getContext("2d", { willReadFrequently: true });   // draws the words that need a picture
    var page = null, y = 0, number = 0, spots = {}, links = [], pages = [], inked = false, marks = [], pics = {};
    var black = L.rgb(0, 0, 0), blue = L.rgb(0.05, 0.25, 0.6), grey = L.rgb(0.35, 0.35, 0.35);

    function fontOf(r) { return r.mono ? fonts[r.b ? "mb" : "m"] : fonts[(r.b ? "b" : "") + (r.i ? "i" : "") || "r"]; }
    function cssFont(r, size, t) { return (r.i ? "italic " : "") + (r.b ? "bold " : "") + size + "px " + (r.mono ? "monospace" : !CJK.test(t) ? '"Times New Roman", serif' : '"Songti SC", "Noto Serif CJK TC", "Noto Serif CJK SC", "SimSun", "PMingLiU", serif'); }
    function width(t, r, size) { if (plain(t)) { return fontOf(r).widthOfTextAtSize(t, size); } ink.font = cssFont(r, size * SCALE, t); return ink.measureText(t).width / SCALE; }

    function stampInk() {   // puts the drawn words of this page on the page as one black 1-bit picture
      if (!inked) { return; }
      var w = ink.canvas.width, h = ink.canvas.height, d = ink.getImageData(0, 0, w, h).data, row = w + 7 >> 3, bits = new Uint8Array(row * h).fill(255);
      for (var i = 0, p = 3; i < w * h; i++, p += 4) { if (d[p] > 110) { var x = i % w; bits[((i / w) | 0) * row + (x >> 3)] &= ~(128 >> (x & 7)); } }
      var ref = pdf.context.register(pdf.context.flateStream(bits, { Type: "XObject", Subtype: "Image", Width: w, Height: h, ImageMask: true, BitsPerComponent: 1 }));
      var key = page.node.newXObject("Ink", ref);
      page.pushOperators(L.pushGraphicsState(), L.setFillingColor(black), L.concatTransformationMatrix(W, 0, 0, H, 0, 0), L.drawObject(key), L.popGraphicsState());
      inked = false;
    }
    function newPage(noNumber) {
      if (page) { stampInk(); }
      page = pdf.addPage([W, H]); pages.push(page); number++; y = H - M;
      if (!noNumber) { var s = String(number), z = SIZE * 0.8; page.drawText(s, { x: (W - fonts.r.widthOfTextAtSize(s, z)) / 2, y: M * 0.45, size: z, font: fonts.r, color: grey }); }
    }
    function room(h) { if (y - h < M) { newPage(); } }
    function here(ids) { ids.forEach(function (id) { spots[id] = { page: page, y: Math.min(H, y + SIZE) }; }); }

    function drawInk(t, r, x, base, size, rtl) {
      if (!inked) { ink.canvas.width = Math.round(W * SCALE); ink.canvas.height = Math.round(H * SCALE); inked = true; }
      ink.font = cssFont(r, size * SCALE, t); ink.fillStyle = "#000"; ink.textBaseline = "alphabetic"; ink.direction = rtl ? "rtl" : "ltr"; ink.textAlign = rtl ? "right" : "left";
      ink.fillText(t, x * SCALE, (H - base) * SCALE);
    }

    // Splits runs into words, fits the words into lines, and gives the lines back
    function wrap(runs, size, room1, keepSpaces) {
      var lines = [], line = { words: [], w: 0 }, space = false;
      function next() { lines.push(line); line = { words: [], w: 0 }; space = false; }
      runs.forEach(function (r) {
        if (r.br) { next(); return; }
        var z = r.sup || r.sub ? size * 0.68 : r.mono ? size * 0.9 : size;
        var bits = keepSpaces ? r.t.replace(/\t/g, "    ").split(/(\n)/) : r.t.split(/(\s+)/);
        bits.forEach(function (bit) {
          if (!bit) { return; }
          if (keepSpaces ? bit === "\n" : /^\s+$/.test(bit)) { if (keepSpaces) { next(); } else { space = line.words.length > 0; } return; }
          var pieces = CJK.test(bit) ? bit.match(/[\u3000-\u30ff\u3400-\u9fff\uf900-\ufaff\uff00-\uffef][\u3001\u3002\uff01\uff0c\uff1a\uff1b\uff1f\u300d\u300f\u201d\u2019)\u300b]*|[^\u3000-\u30ff\u3400-\u9fff\uf900-\ufaff\uff00-\uffef]+/g) : [bit];   // Chinese and Japanese can break after any character
          pieces.forEach(function (t, n) {
            var gap = space && n === 0 ? width(" ", r, z) : 0, w = width(t, r, z);
            if (line.w + gap + w > room1 && line.words.length) { next(); gap = 0; }
            while (w > room1 && t.length > 1) {   // longer than a whole line: cut it
              var cut = t.length - 1; while (cut > 1 && width(t.slice(0, cut), r, z) > room1) { cut = Math.min(cut - 1, Math.floor(cut * 0.9)); }
              line.words.push({ t: t.slice(0, cut), x: 0, w: width(t.slice(0, cut), r, z), r: r, z: z }); next(); t = t.slice(cut); w = width(t, r, z); gap = 0;
            }
            line.words.push({ t: t, x: line.w + gap, w: w, r: r, z: z, gap: gap }); line.w += gap + w;
            space = false;
          });
        });
      });
      if (line.words.length) { lines.push(line); }
      return lines;
    }

    function drawLine(line, x, base, size, room1, align, rtl) {
      if (rtl) { drawInk(line.words.map(function (w, i) { return (i && w.gap ? " " : "") + w.t; }).join(""), line.words[0] ? line.words[0].r : {}, x + room1, base, size, true); return; }
      var shift = align === "center" ? (room1 - line.w) / 2 : align === "right" ? room1 - line.w : 0;
      line.words.forEach(function (w) {
        var at = x + shift + w.x, up = base + (w.r.sup ? size * 0.35 : w.r.sub ? -size * 0.15 : 0), colour = w.r.link ? blue : black;
        if (plain(w.t)) { page.drawText(w.t, { x: at, y: up, size: w.z, font: fontOf(w.r), color: colour }); } else { drawInk(w.t, w.r, at, up, w.z); }
        if (w.r.u || w.r.s) { page.drawLine({ start: { x: at, y: up + (w.r.s ? w.z * 0.25 : -1.2) }, end: { x: at + w.w, y: up + (w.r.s ? w.z * 0.25 : -1.2) }, thickness: 0.5, color: colour }); }
        if (w.r.link) { links.push({ page: page, box: [at, base - size * 0.25, at + w.w, base + size * 0.8], to: w.r.link }); }
      });
    }

    async function picture(key) {
      if (!(key in pics)) {
        var im = book.images[key];
        try { pics[key] = im.type === "image/jpeg" ? await pdf.embedJpg(im.bytes) : await pdf.embedJpg(await redraw(im.bytes, im.type, "image/jpeg")); } catch (e) { pics[key] = null; }
      }
      return pics[key];
    }

    async function table(b) {
      var cols = Math.max.apply(null, b.rows.map(function (r) { return r.reduce(function (n, c) { return n + c.span; }, 0); })), cw = (W - 2 * M) / cols, z = SIZE * (cols > 4 ? 0.75 : 0.88), lead = z * 1.3;
      if (cols > 8) { b.rows.forEach(function (r) { var runs = []; r.forEach(function (c, i) { if (i) { runs.push({ t: "  |  " }); } runs = runs.concat(c.runs); }); wrap(runs, z, W - 2 * M).forEach(function (l) { room(lead); y -= lead; drawLine(l, M, y + 3, z, W - 2 * M); }); }); return; }
      b.rows.forEach(function (r) {
        var cells = r.map(function (c) { return wrap(c.head ? c.runs.map(function (x) { return Object.assign({}, x, { b: true }); }) : c.runs, z, cw * c.span - 8); });
        var most = Math.max.apply(null, cells.map(function (c) { return c.length; }).concat(1)), from = 0;
        while (from < most) {   // a row taller than what is left of the page carries on over the page
          room(lead * Math.min(2, most - from) + 6);
          var fit = Math.min(most - from, Math.floor((y - M - 6) / lead)), h = fit * lead + 6, col = 0;
          r.forEach(function (c, i) {
            var x = M + col * cw; col += c.span;
            page.drawRectangle({ x: x, y: y - h, width: cw * c.span, height: h, borderWidth: 0.5, borderColor: grey });
            cells[i].slice(from, from + fit).forEach(function (l, n) { drawLine(l, x + 4, y - 3 - lead * (n + 1) + lead * 0.28, z, cw * c.span - 8); });
          });
          y -= h; from += fit;
        }
      });
    }

    // First page: the cover, or the title in large letters
    newPage(true);
    var cover = book.cover && await picture(book.cover);
    if (cover) { var kf = Math.min(W / cover.width, H / cover.height); page.drawImage(cover, { x: (W - cover.width * kf) / 2, y: (H - cover.height * kf) / 2, width: cover.width * kf, height: cover.height * kf }); }
    else {
      y = H * 0.68;
      wrap([{ t: book.title, b: true }], SIZE * 2.2, W - 2 * M).forEach(function (l) { drawLine(l, M, y, SIZE * 2.2, W - 2 * M, "center"); y -= SIZE * 2.8; });
      if (book.author) { y -= SIZE; wrap([{ t: book.author }], SIZE * 1.3, W - 2 * M).forEach(function (l) { drawLine(l, M, y, SIZE * 1.3, W - 2 * M, "center"); y -= SIZE * 1.8; }); }
    }
    for (var ci = 0; ci < book.chapters.length; ci++) {
      var c = book.chapters[ci], blocks = flatten(c.body);
      newPage(); here([c.id]); marks.push({ title: c.title, page: page, untitled: c.untitled });
      for (var bi = 0; bi < blocks.length; bi++) {
        var b = blocks[bi], wait = breathe(); if (wait) { await wait; }
        if (b.type === "img") {
          var im = book.images[b.key] && await picture(b.key);
          if (im) {
            var f = Math.min(1, (W - 2 * M) / (im.width * 0.6), (H - 2 * M - SIZE) / (im.height * 0.6)) * 0.6, ih = im.height * f;
            room(ih + SIZE * 0.6); here(b.ids);
            page.drawImage(im, { x: (W - im.width * f) / 2, y: y - ih, width: im.width * f, height: ih }); y -= ih + SIZE * 0.8;
          }
          continue;
        }
        if (b.type === "gap") { here(b.ids); continue; }
        if (b.type === "hr") { room(SIZE * 2); here(b.ids); y -= SIZE; page.drawLine({ start: { x: W * 0.35, y: y }, end: { x: W * 0.65, y: y }, thickness: 0.6, color: grey }); y -= SIZE; continue; }
        if (b.type === "table") { room(SIZE * 3); here(b.ids); await table(b); y -= SIZE; continue; }
        var head = b.type === "h", size = head ? SIZE * [1.9, 1.9, 1.6, 1.3, 1.15, 1.05, 1][b.level] : SIZE, lead = size * (head ? 1.22 : 1.38), left = M + SIZE * 1.6 * Math.min(6, (b.indent || 0) + (b.quote || 0)), wide = W - M - left - (b.quote ? SIZE : 0);
        var runs = head ? b.runs.map(function (r) { return r.br ? r : Object.assign({}, r, { b: true }); }) : b.type === "pre" ? b.runs.map(function (r) { return r.br ? r : Object.assign({}, r, { mono: true }); }) : b.runs;
        var rtl = /[\u0590-\u08ff]/.test(b.runs.map(function (r) { return r.t || ""; }).join("")), rows = wrap(runs, size, wide, b.type === "pre");
        if (head) { if (y < H - M) { y -= size * 0.6; } room(lead * rows.length + SIZE * 3); }   // a heading stays with the text under it
        else if (rows.length > 1) { room(lead * 2); }
        here(b.ids);
        rows.forEach(function (l, n) {
          room(lead); y -= lead;
          if (n === 0 && b.mark) { page.drawText(b.mark, { x: left - fonts.r.widthOfTextAtSize(b.mark, size) - size * 0.4, y: y + size * 0.3, size: size, font: fonts.r }); }
          drawLine(l, left, y + size * 0.3, size, wide, b.align, rtl);
        });
        y -= head ? SIZE * 0.45 : b.indent ? SIZE * 0.2 : SIZE * 0.5;
      }
      progress(0.9 * (ci + 1) / book.chapters.length, "Laying out chapter " + (ci + 1) + " of " + book.chapters.length);
    }
    stampInk();

    // Links and bookmarks
    var X = pdf.context;
    links.forEach(function (l) {
      var spot = l.to[0] === "#" ? spots[l.to.slice(1)] : null;
      if (l.to[0] === "#" && !spot) { return; }
      var note = { Type: "Annot", Subtype: "Link", Rect: l.box, Border: [0, 0, 0] };
      if (spot) { note.Dest = [spot.page.ref, "XYZ", null, spot.y, null]; } else { note.A = { Type: "Action", S: "URI", URI: L.PDFString.of(encodeURI(decodeSafe(l.to))) }; }
      l.page.node.addAnnot(X.register(X.obj(note)));
    });
    var named = marks.filter(function (m) { return !m.untitled; }); if (named.length) { marks = named; }
    var top = X.nextRef(), refs = marks.map(function () { return X.nextRef(); });
    marks.forEach(function (m, i) {
      var d = { Title: L.PDFHexString.fromText(m.title), Parent: top, Dest: [m.page.ref, "Fit"] };
      if (i) { d.Prev = refs[i - 1]; } if (i < refs.length - 1) { d.Next = refs[i + 1]; }
      X.assign(refs[i], X.obj(d));
    });
    X.assign(top, X.obj({ Type: "Outlines", First: refs[0], Last: refs[refs.length - 1], Count: refs.length }));
    pdf.catalog.set(L.PDFName.of("Outlines"), top);
    progress(0.95, "Saving the PDF");
    return pdf.save({ objectsPerTick: 40 });
  }
  function decodeSafe(u) { try { return decodeURI(u); } catch (e) { return u; } }

  var MAKERS = { epub: makeEpub, mobi: makeMobi, pdf: makePdf, fb2: makeFb2, txt: makeTxt, html: makeHtml };
  window.EbookWrite = { make: function (kind, book, options, progress) { return MAKERS[kind](book, options, progress); } };
})();
