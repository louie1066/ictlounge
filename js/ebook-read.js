/* E-book Converter, part 1: opening a book (tools/ebook-converter.html).
   EbookRead.open(file, bytes, onProgress) resolves to one simple "book", whatever the file type was:
     { format, title, author, lang, cover: imageKey or "", images: { key: { type, bytes } },
       chapters: [{ title, body }] }
   body is a <div> holding only safe, simple tags (see KEEP). Pictures are <img src="imageKey">, links inside the book are
   <a href="#id">, and every chapter has the id "c0", "c1" and so on. js/ebook-write.js turns this into the new file.
   Everything runs in the browser. Books locked with DRM are refused (error.locked = true); nothing here removes a lock.
   MOBI and AZW3 are opened with js/vendor/foliate/mobi.js and PDF with PDF.js; both load only when they are needed. */
(function () {
  "use strict";
  var me = document.currentScript;
  var BASE = me ? me.src : location.href;
  var PDFJS = new URL("vendor/pdfjs-6.5.438/", BASE).href;
  var XLINK = "http://www.w3.org/1999/xlink";

  // ---------- small helpers ----------

  // Lets the page draw (and the animation move) during long work: waits a moment if 12 ms have passed since the last wait
  var last = 0;
  function breathe() {
    if (performance.now() - last < 12) { return null; }
    return new Promise(function (resolve) { setTimeout(function () { last = performance.now(); resolve(); }, 0); });
  }

  function problem(text, locked) { var e = new Error(text); e.friendly = true; e.locked = !!locked; return e; }

  function textOf(bytes) {   // bytes to text: byte order mark, then the encoding the file names, then UTF-8, then Windows-1252
    if (bytes[0] === 0xff && bytes[1] === 0xfe) { return new TextDecoder("utf-16le").decode(bytes); }
    if (bytes[0] === 0xfe && bytes[1] === 0xff) { return new TextDecoder("utf-16be").decode(bytes); }
    var head = new TextDecoder("latin1").decode(bytes.subarray(0, 1024));
    var named = /<\?xml[^>]*encoding=["']([\w-]+)/i.exec(head) || /<meta[^>]*charset=["']?([\w-]+)/i.exec(head);
    try { return new TextDecoder("utf-8", { fatal: true }).decode(bytes); } catch (e) { /* not UTF-8 */ }
    try { return new TextDecoder(named ? named[1] : "windows-1252").decode(bytes); } catch (e) { return new TextDecoder("windows-1252").decode(bytes); }
  }

  function parseXml(text) {
    var doc = new DOMParser().parseFromString(text.replace(/^\uFEFF/, "").trimStart(), "application/xml");
    return doc.querySelector("parsererror") ? null : doc;
  }

  var VOID = /^(area|base|br|col|embed|hr|img|input|link|meta|source|track|wbr)$/i;
  function parsePage(text) {   // a book page: strict XHTML if it is well formed, otherwise the forgiving HTML parser
    var doc = new DOMParser().parseFromString(text.replace(/^\uFEFF/, "").trimStart(), "application/xhtml+xml");
    if (!doc.querySelector("parsererror") && doc.querySelector("body")) { return doc; }
    text = text.replace(/<([a-zA-Z][\w:-]*)((?:\s[^<>]*?)?)\s*\/>/g, function (all, tag, rest) { return VOID.test(tag) ? all : "<" + tag + rest + "></" + tag + ">"; });
    return new DOMParser().parseFromString(text, "text/html");
  }

  function byTag(node, name) {   // finds tags by local name, whatever their namespace prefix is
    return node ? Array.prototype.slice.call(node.getElementsByTagNameNS("*", name)) : [];
  }
  function tidy(s) { return (s || "").replace(/\s+/g, " ").trim(); }

  function pictureType(b) {   // the real type of a picture, from its first bytes
    if (b[0] === 0xff && b[1] === 0xd8) { return "image/jpeg"; }
    if (b[0] === 0x89 && b[1] === 0x50) { return "image/png"; }
    if (b[0] === 0x47 && b[1] === 0x49 && b[2] === 0x46) { return "image/gif"; }
    if (b[0] === 0x42 && b[1] === 0x4d) { return "image/bmp"; }
    if (b[0] === 0x52 && b[1] === 0x49 && b[8] === 0x57 && b[9] === 0x45) { return "image/webp"; }
    if (/<svg[\s>]/i.test(new TextDecoder("latin1").decode(b.subarray(0, 2000)))) { return "image/svg+xml"; }
    return "";
  }

  function fromBase64(s) { return Uint8Array.from(atob(s.replace(/[^A-Za-z0-9+/=]/g, "")), function (c) { return c.charCodeAt(0); }); }

  // Pictures, each stored once. The formats e-readers cannot show (WebP, SVG, BMP) are redrawn as PNG or JPEG.
  function Shelf() { this.images = {}; this.known = {}; this.count = 0; }
  Shelf.prototype.add = function (name, bytes) {
    var self = this;
    if (name in this.known) { return Promise.resolve(this.known[name]); }
    var type = bytes && bytes.length ? pictureType(bytes) : "";
    function keep(t, b) { var key = "img" + (++self.count); self.images[key] = { type: t, bytes: b }; self.known[name] = key; return key; }
    if (!type) { this.known[name] = ""; return Promise.resolve(""); }
    if (/jpeg|png|gif/.test(type)) { return Promise.resolve(keep(type, bytes)); }
    return redraw(bytes, type, type === "image/bmp" ? "image/jpeg" : "image/png").then(function (b) { return keep(pictureType(b), b); })
      .catch(function () { self.known[name] = ""; return ""; });
  };

  function redraw(bytes, from, to) {
    return new Promise(function (resolve, reject) {
      var url = URL.createObjectURL(new Blob([bytes], { type: from })), img = new Image();
      img.onload = function () {
        var w = img.naturalWidth || 800, h = img.naturalHeight || 600, k = Math.min(1, 2000 / Math.max(w, h));
        var c = document.createElement("canvas");
        c.width = Math.max(1, Math.round(w * k)); c.height = Math.max(1, Math.round(h * k));
        var g = c.getContext("2d");
        if (to === "image/jpeg") { g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); }
        g.drawImage(img, 0, 0, c.width, c.height);
        URL.revokeObjectURL(url);
        canvasBytes(c, to).then(resolve, reject);
      };
      img.onerror = function () { URL.revokeObjectURL(url); reject(new Error("picture")); };
      img.src = url;
    });
  }

  function canvasBytes(canvas, type) {
    return new Promise(function (resolve, reject) {
      canvas.toBlob(function (blob) {
        if (!blob) { reject(new Error("picture")); return; }
        blob.arrayBuffer().then(function (b) { resolve(new Uint8Array(b)); }, reject);
      }, type, 0.88);
    });
  }

  // ---------- cleaning a page ----------
  // Copies a page's text into a new <div>, keeping only the tags in KEEP (renamed where two mean the same). Scripts, forms,
  // styles and everything else are left out, so nothing from the book can run. Bold, italic, centred and hidden text set in
  // the book's style sheets is found first (see styleMap) and turned into plain tags.
  var KEEP = { p: "p", h1: "h1", h2: "h2", h3: "h3", h4: "h4", h5: "h5", h6: "h6", i: "i", em: "i", cite: "i", dfn: "i", b: "b", strong: "b", u: "u", ins: "u",
    s: "s", del: "s", strike: "s", sub: "sub", sup: "sup", br: "br", hr: "hr", ul: "ul", ol: "ol", li: "li", dl: "dl", dt: "dt", dd: "dd",
    blockquote: "blockquote", pre: "pre", code: "code", tt: "code", kbd: "code", samp: "code", table: "table", thead: "thead", tbody: "tbody", tfoot: "tfoot",
    tr: "tr", td: "td", th: "th", caption: "caption", a: "a", div: "div", section: "div", article: "div", figure: "div", header: "div", footer: "div", aside: "div",
    main: "div", nav: "div", figcaption: "p", center: "div", ruby: "ruby", rt: "rt", rp: "rp" };
  var DROP = /^(script|style|head|title|iframe|object|embed|form|input|button|select|textarea|audio|video|template|link|meta|noscript|annotation|annotation-xml)$/;

  function styleMap(doc, cssTexts) {
    var map = new Map();
    function note(el, style) {
      var m = map.get(el) || {};
      if (style.fontStyle) { m.i = /italic|oblique/.test(style.fontStyle); }
      if (style.fontWeight) { m.b = /bold/.test(style.fontWeight) || Number(style.fontWeight) >= 600; }
      if (style.textAlign) { m.align = /^(center|right)$/.test(style.textAlign) ? style.textAlign : ""; }
      if (style.display) { m.hide = style.display === "none"; }
      map.set(el, m);
    }
    cssTexts.forEach(function (css) {
      var sheet;
      try { sheet = new CSSStyleSheet(); sheet.replaceSync(css.replace(/@import[^;]+;/g, "")); } catch (e) { return; }
      Array.prototype.forEach.call(sheet.cssRules, function (rule) {
        var s = rule.style;
        if (!rule.selectorText || !s || !(s.fontStyle || s.fontWeight || s.textAlign || s.display)) { return; }
        try { doc.querySelectorAll(rule.selectorText).forEach(function (el) { note(el, s); }); } catch (e) { /* a selector for another kind of page */ }
      });
    });
    doc.querySelectorAll("[style]").forEach(function (el) {
      var probe = document.createElement("span");
      probe.style.cssText = el.getAttribute("style");
      note(el, probe.style);
    });
    return map;
  }

  // opts: css (style sheet texts), image(src, el) -> Promise of a key, link(href, el) -> "#id", "http..." or "", id(el) -> new id or ""
  async function clean(doc, opts) {
    var out = document.implementation.createHTMLDocument("").createElement("div");
    var styles = styleMap(doc, opts.css || []);
    async function walk(from, to, inHeading) {
      for (var node = from.firstChild; node; node = node.nextSibling) {
        if (node.nodeType === 3 || node.nodeType === 4) { to.appendChild(to.ownerDocument.createTextNode(node.data.replace(/\u00AD/g, ""))); continue; }
        if (node.nodeType !== 1) { continue; }
        var wait = breathe(); if (wait) { await wait; }
        var tag = node.localName.toLowerCase(), look = styles.get(node) || {};
        if (DROP.test(tag) || look.hide || node.hasAttribute("hidden")) { continue; }
        var id = opts.id ? opts.id(node) : "";
        if (tag === "img" || tag === "image" || tag === "svg") {
          var el2 = tag === "svg" ? byTag(node, "image")[0] || node : node;
          var key = await opts.image(el2.getAttribute("src") || el2.getAttribute("href") || el2.getAttributeNS(XLINK, "href") || "", el2);
          if (key) {
            var img = to.ownerDocument.createElement("img");
            img.setAttribute("src", key);
            img.setAttribute("alt", tidy(el2.getAttribute("alt")));
            if (id) { img.id = id; }
            to.appendChild(img);
          }
          continue;
        }
        var name = KEEP[tag], el = to;
        if (name === "a") {
          var href = node.getAttribute("href") || node.getAttributeNS(XLINK, "href") || node.getAttribute("filepos");   // filepos: old Kindle links
          href = href && opts.link ? opts.link(href, node) : "";
          if (href) { el = to.appendChild(to.ownerDocument.createElement("a")); el.setAttribute("href", href); }
          else if (id) { el = to.appendChild(to.ownerDocument.createElement("span")); }
        } else if (name) { el = to.appendChild(to.ownerDocument.createElement(name)); }
        else if (id) { el = to.appendChild(to.ownerDocument.createElement("span")); }
        if (el !== to) {
          if (id) { el.id = id; }
          ["colspan", "rowspan", "start"].forEach(function (a) { if (/^\d+$/.test(node.getAttribute(a) || "")) { el.setAttribute(a, node.getAttribute(a)); } });
          var align = look.align || (tag === "center" ? "center" : /^(center|right)$/i.test(node.getAttribute("align") || "") ? node.getAttribute("align").toLowerCase() : "");
          if (align && /^(p|div|h\d|td|th)$/.test(name)) { el.setAttribute("style", "text-align: " + align); }
        }
        var heading = inHeading || /^h\d$/.test(name || "");
        if (look.i && name !== "i") { el = el.appendChild(to.ownerDocument.createElement("i")); }
        if (look.b && name !== "b" && !heading && tag !== "body") { el = el.appendChild(to.ownerDocument.createElement("b")); }
        await walk(node, el, heading);
      }
    }
    await walk(doc.body || doc.documentElement, out, false);
    return out;
  }

  // Bold and italic set on a whole block end up as <i><p>..</p></i>; e-readers want <p><i>..</i></p>. walk() above puts them inside
  // the block, but a styled <div> can still hold blocks: push the tag down to the blocks inside it.
  var BLOCK = "p,h1,h2,h3,h4,h5,h6,div,ul,ol,li,dl,dt,dd,blockquote,pre,table,hr";
  function pushDown(root) {
    for (var guard = 0; guard < 12; guard++) {
      var bad = Array.prototype.filter.call(root.querySelectorAll("i,b,u,s,code,sub,sup"), function (el) { return el.querySelector(BLOCK); });
      if (!bad.length) { return; }
      bad.forEach(function (el) {
        var kids = Array.prototype.slice.call(el.childNodes), run = null;
        kids.forEach(function (kid) {
          var isBlock = kid.nodeType === 1 && (kid.matches(BLOCK) || kid.querySelector(BLOCK));
          if (!isBlock) {
            if (!run) { run = el.cloneNode(false); el.parentNode.insertBefore(run, el); }
            run.appendChild(kid); return;
          }
          run = null;
          el.parentNode.insertBefore(kid, el);
          if (/^(hr)$/.test(kid.localName)) { return; }
          if (/^(ul|ol|dl|table|thead|tbody|tfoot|tr)$/.test(kid.localName)) {
            kid.querySelectorAll("li,dt,dd,td,th").forEach(function (cell) { if (!cell.querySelector("ul,ol,dl,table")) { wrap(cell); } });
          } else { wrap(kid); }
        });
        el.remove();
        function wrap(box) { var w = box.ownerDocument.createElement(el.localName); while (box.firstChild) { w.appendChild(box.firstChild); } box.appendChild(w); }
      });
    }
  }

  function headingText(body) { var h = body.querySelector("h1,h2,h3"); return h ? tidy(h.textContent).slice(0, 120) : ""; }
  function isEmpty(body) { return !tidy(body.textContent) && !body.querySelector("img"); }

  // Files that are one long page (TXT, HTML, some MOBI): start a new chapter at each main heading
  function splitAtHeadings(chapter) {
    var body = chapter.body;
    while (body.children.length === 1 && body.firstElementChild.localName === "div" && !tidy(Array.prototype.filter.call(body.childNodes, function (n) { return n.nodeType === 3; }).map(function (n) { return n.data; }).join(""))) { body = body.firstElementChild; }
    var level = ["H1", "H2", "H3"].filter(function (t) { return Array.prototype.filter.call(body.children, function (c) { return c.tagName === t; }).length > 1; })[0];
    if (!level) { return [chapter]; }
    var parts = [], now = null;
    Array.prototype.slice.call(body.childNodes).forEach(function (n) {
      if (!now || n.tagName === level) { now = { title: n.tagName === level ? tidy(n.textContent) : "", body: body.ownerDocument.createElement("div") }; parts.push(now); }
      now.body.appendChild(n);
    });
    return parts.filter(function (p) { return !isEmpty(p.body); });
  }

  function finish(book) {
    book.chapters = book.chapters.filter(function (c) { return !isEmpty(c.body) || c.body.querySelector("[id]"); });
    if (book.chapters.length === 1) { book.chapters = splitAtHeadings(book.chapters[0]); }
    if (!book.chapters.some(function (c) { return !isEmpty(c.body); })) { throw problem("No text or pictures were found in this book."); }
    var n = 0;
    book.chapters.forEach(function (c) {
      pushDown(c.body);
      c.title = tidy(c.title) || headingText(c.body);
      if (!c.title) { c.untitled = true; c.title = "Part " + (++n); }
    });
    // A link to a place that is not in the book any more is turned back into plain text
    var ids = {};
    book.chapters.forEach(function (c, i) {
      var old = c.id; c.id = "c" + i;
      if (old) { ids[old] = c.id; }
      ids[c.id] = c.id;
    });
    book.chapters.forEach(function (c) { c.body.querySelectorAll("[id]").forEach(function (el) { ids[el.id] = el.id; }); });
    book.chapters.forEach(function (c) {
      c.body.querySelectorAll('a[href^="#"]').forEach(function (a) {
        var to = ids[a.getAttribute("href").slice(1)];
        if (to) { a.setAttribute("href", "#" + to); } else { a.replaceWith.apply(a, Array.prototype.slice.call(a.childNodes)); }
      });
    });
    book.title = tidy(book.title); book.author = tidy(book.author).replace(/^unknown$/i, "");
    book.lang = /^[A-Za-z]{2,3}(-[A-Za-z0-9]+)*$/.test(book.lang || "") ? book.lang : "en";
    return book;
  }

  function safeUrl(href) { return /^(https?:|mailto:)/i.test(href.trim()) ? href.trim() : ""; }

  // ---------- ZIP (an EPUB is a ZIP file) ----------
  function openZip(bytes) {
    var v = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength), end = bytes.length - 22, files = {};
    while (end >= 0 && v.getUint32(end, true) !== 0x06054b50) { end--; }
    if (end < 0) { throw problem("This file is damaged or is not a real e-book, so it could not be opened."); }
    var count = v.getUint16(end + 10, true), at = v.getUint32(end + 16, true);
    for (var i = 0; i < count && at + 46 <= bytes.length && v.getUint32(at, true) === 0x02014b50; i++) {
      var nameLen = v.getUint16(at + 28, true);
      files[new TextDecoder().decode(bytes.subarray(at + 46, at + 46 + nameLen))] = { how: v.getUint16(at + 10, true), size: v.getUint32(at + 20, true), at: v.getUint32(at + 42, true) };
      at += 46 + nameLen + v.getUint16(at + 30, true) + v.getUint16(at + 32, true);
    }
    var lower = {};
    Object.keys(files).forEach(function (n) { lower[n.toLowerCase()] = n; });
    return {
      names: Object.keys(files),
      read: async function (name) {
        var f = files[name] || files[lower[name.toLowerCase()]];
        if (!f) { return null; }
        var start = f.at + 30 + v.getUint16(f.at + 26, true) + v.getUint16(f.at + 28, true), raw = bytes.subarray(start, start + f.size);
        if (f.how === 0) { return raw; }
        if (f.how !== 8) { throw problem("This file uses a kind of compression that this tool cannot open."); }
        return new Uint8Array(await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream("deflate-raw"))).arrayBuffer());
      }
    };
  }

  function joinPath(base, href) {   // "OEBPS/text/a.xhtml" + "../images/b.jpg" = "OEBPS/images/b.jpg"
    var path = href.split("#")[0].split("?")[0];
    try { path = decodeURIComponent(path); } catch (e) { /* keep it as it is */ }
    var parts = path[0] === "/" ? [] : base.split("/").slice(0, -1);
    path.split("/").forEach(function (p) { if (p === "..") { parts.pop(); } else if (p && p !== ".") { parts.push(p); } });
    return parts.join("/");
  }

  // ---------- EPUB ----------
  async function readEpub(zip, progress) {
    var lock = await zip.read("META-INF/encryption.xml");
    if (lock) {   // scrambled fonts are harmless (the fonts are not used); anything else is DRM
      var methods = byTag(parseXml(textOf(lock)), "EncryptedData").map(function (d) { var m = byTag(d, "EncryptionMethod")[0]; return m ? m.getAttribute("Algorithm") : ""; });
      if (methods.some(function (a) { return !/idpf\.org\/2008\/embedding|ns\.adobe\.com\/pdf\/enc#RC/.test(a); })) { throw lockedBook(); }
    }
    var box = await zip.read("META-INF/container.xml"), root = box && byTag(parseXml(textOf(box)), "rootfile")[0];
    var opfPath = root ? root.getAttribute("full-path") : zip.names.filter(function (n) { return /\.opf$/i.test(n); })[0];
    var opfBytes = opfPath && await zip.read(opfPath), opf = opfBytes && parseXml(textOf(opfBytes));
    if (!opf) { throw problem("This EPUB is damaged: its contents list is missing."); }
    var items = {}, byPath = {};
    byTag(opf, "item").forEach(function (it) {
      var o = { path: joinPath(opfPath, it.getAttribute("href") || ""), type: it.getAttribute("media-type") || "", props: it.getAttribute("properties") || "" };
      items[it.getAttribute("id")] = o; byPath[o.path] = o;
    });
    var meta = function (n) { var e = byTag(opf, n)[0]; return e ? e.textContent : ""; };
    var spine = byTag(opf, "itemref").map(function (r) { return items[r.getAttribute("idref")]; })
      .filter(function (o) { return o && /html|xml/.test(o.type) && !/image/.test(o.type) && !/\bnav\b/.test(o.props); });
    var shelf = new Shelf(), book = { format: "epub", title: meta("title"), author: byTag(opf, "creator").map(function (c) { return tidy(c.textContent); }).join(", "), lang: tidy(meta("language")), images: shelf.images, cover: "", chapters: [] };
    async function picture(path) { return shelf.add(path, path in shelf.known ? null : await zip.read(path)); }

    // Chapter names from the contents list (EPUB 3 nav page or EPUB 2 NCX file)
    var names = {}, tocItem = Object.keys(items).map(function (k) { return items[k]; }).filter(function (o) { return /\bnav\b/.test(o.props); })[0];
    var ncxItem = Object.keys(items).map(function (k) { return items[k]; }).filter(function (o) { return /ncx/.test(o.type); })[0];
    if (tocItem) {
      var navBytes = await zip.read(tocItem.path), navs = navBytes ? byTag(parsePage(textOf(navBytes)), "nav") : [];
      byTag(navs.filter(function (n) { return /toc/.test(n.getAttribute("epub:type") || n.getAttributeNS("http://www.idpf.org/2007/ops", "type") || ""); })[0] || navs[0], "a")
        .forEach(function (a) { nameIt(joinPath(tocItem.path, a.getAttribute("href") || ""), a.textContent); });
    }
    if (ncxItem && !Object.keys(names).length) {
      var ncxBytes = await zip.read(ncxItem.path);
      byTag(ncxBytes && parseXml(textOf(ncxBytes)), "navPoint").forEach(function (p) {
        var label = byTag(p, "text")[0], c = byTag(p, "content")[0];
        if (label && c) { nameIt(joinPath(ncxItem.path, c.getAttribute("src") || ""), label.textContent); }
      });
    }
    function nameIt(path, name) { if (!(path in names)) { names[path] = tidy(name); } }

    var coverMeta = byTag(opf, "meta").filter(function (m) { return m.getAttribute("name") === "cover"; })[0];
    var coverItem = Object.keys(items).map(function (k) { return items[k]; }).filter(function (o) { return /cover-image/.test(o.props); })[0] || (coverMeta && items[coverMeta.getAttribute("content")]);
    if (coverItem && /^image/.test(coverItem.type)) { book.cover = await picture(coverItem.path); }

    var pages = [], order = {}, wanted = {};
    for (var i = 0; i < spine.length; i++) {
      var bytes = await zip.read(spine[i].path);
      if (!bytes) { continue; }
      order[spine[i].path] = pages.length;
      pages.push({ path: spine[i].path, doc: parsePage(textOf(bytes)) });
      pages[pages.length - 1].doc.querySelectorAll("a[href*='#']").forEach(function (a) {
        var h = a.getAttribute("href"), to = h[0] === "#" ? spine[i].path : joinPath(spine[i].path, h);
        try { wanted[to + "#" + decodeURIComponent(h.split("#")[1])] = 1; } catch (e) { /* a broken link */ }
      });
      progress(0.3 * (i + 1) / spine.length, "Opening the book");
    }
    var css = {};
    for (i = 0; i < pages.length; i++) {
      var page = pages[i], sheets = [];
      var links = byTag(page.doc, "link").filter(function (l) { return /stylesheet/i.test(l.getAttribute("rel") || ""); });
      for (var k = 0; k < links.length; k++) {
        var path = joinPath(page.path, links[k].getAttribute("href") || "");
        if (!(path in css)) { var cb = await zip.read(path); css[path] = cb ? textOf(cb) : ""; }
        sheets.push(css[path]);
      }
      byTag(page.doc, "style").forEach(function (s) { sheets.push(s.textContent); });
      var body = await clean(page.doc, {
        css: sheets,
        image: function (src, el) {
          if (/^data:image\/[\w+.-]+;base64,/.test(src)) { return shelf.add(src, fromBase64(src.split(",")[1])); }
          if (el.localName === "svg") { return shelf.add("svg" + shelf.count + Math.random(), new TextEncoder().encode(new XMLSerializer().serializeToString(el))); }
          return src ? picture(joinPath(page.path, src)) : Promise.resolve("");
        },
        link: function (href) {
          if (safeUrl(href)) { return safeUrl(href); }
          if (/^[a-z][\w+.-]*:/i.test(href)) { return ""; }
          var to = href[0] === "#" ? page.path : joinPath(page.path, href), frag = href.split("#")[1];
          if (!(to in order)) { return ""; }
          try { return "#" + (frag ? idFor(order[to], decodeURIComponent(frag)) : "file" + order[to]); } catch (e) { return ""; }
        },
        id: function (el) { var v = el.getAttribute("id") || (el.localName === "a" && el.getAttribute("name")) || ""; return v && wanted[page.path + "#" + v] ? idFor(i, v) : ""; }
      });
      var bodyId = page.doc.body && page.doc.body.getAttribute("id");
      var only = body.querySelectorAll("img");   // a page that is only the cover picture is made again by the writer
      if (i < 2 && !tidy(body.textContent) && only.length === 1 && (!book.cover || only[0].getAttribute("src") === book.cover || /cover/i.test(page.path))) {
        book.cover = book.cover || only[0].getAttribute("src");
        continue;
      }
      if (bodyId && wanted[page.path + "#" + bodyId]) { var mark = body.ownerDocument.createElement("span"); mark.id = idFor(i, bodyId); body.insertBefore(mark, body.firstChild); }
      book.chapters.push({ id: "file" + i, title: names[page.path] || "", body: body });
      progress(0.3 + 0.7 * (i + 1) / pages.length, "Reading chapter " + (i + 1) + " of " + pages.length);
    }
    return book;
  }
  var idMap = {}, idCount = 0;
  function idFor(file, id) { var k = file + "#" + id; if (!(k in idMap)) { idMap[k] = "n" + (++idCount); } return idMap[k]; }   // short, safe, unique ids

  function lockedBook() {
    return problem("This book is locked (DRM), so only the shop\u2019s own apps and e-readers can open it. This tool does not remove locks. It works with books that have no lock, such as free classics or your own writing.", true);
  }

  // ---------- MOBI, AZW, AZW3 ----------
  async function readMobi(file, bytes, progress) {
    var v = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength), rec0 = v.getUint32(78);
    if (v.getUint16(rec0 + 12) !== 0) { throw lockedBook(); }
    progress(0.05, "Opening the book");
    var lib = await import(new URL("vendor/foliate/mobi.js", BASE).href);
    var src;
    try { src = await new lib.MOBI({ unzlib: async function (b) { return new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream("deflate"))).arrayBuffer()); } }).open(file); }
    catch (e) { throw problem("This Kindle book could not be opened. It may be damaged, or be a newer type (KFX) that this tool cannot read."); }
    var shelf = new Shelf(), m = src.metadata || {};
    var book = { format: "mobi", title: m.title, author: [].concat(m.author || []).join(", "), lang: [].concat(m.language || "")[0], images: shelf.images, cover: "", chapters: [] };
    function record(n) { return shelf.known["r" + n] !== undefined ? shelf.add("r" + n, null) : src.mobi.loadResource(n - 1).then(function (b) { return shelf.add("r" + n, new Uint8Array(b)); }).catch(function () { return ""; }); }
    try {
      var x = src.mobi.headers.exth, off = x && x.coverOffset;
      if (off !== undefined && off < 0xffffffff) { book.cover = await record(off + 1); }
    } catch (e) { /* no cover */ }

    var docs = [];
    for (var i = 0; i < src.sections.length; i++) {
      var s = src.sections[i];
      if (!s.createDocument) { docs.push(null); continue; }
      var doc = await s.createDocument();
      if (doc.querySelector("parsererror") || !doc.body) { doc = parsePage(new XMLSerializer().serializeToString(doc)); }
      docs.push(doc);
      progress(0.05 + 0.3 * (i + 1) / src.sections.length, "Opening the book");
    }
    // Links: find the exact place each one points to and give it an id
    var targets = new Map(), hrefs = new Map();
    for (i = 0; i < docs.length; i++) {
      var links = docs[i] ? Array.prototype.slice.call(docs[i].querySelectorAll("a[href], a[filepos]")) : [];
      for (var k = 0; k < links.length; k++) {
        var h = links[k].getAttribute("filepos") ? "filepos:" + links[k].getAttribute("filepos") : links[k].getAttribute("href");
        if (!/^(filepos|kindle:pos):/.test(h)) { continue; }
        hrefs.set(links[k], await place(h));
      }
    }
    async function place(h) {
      try {
        var r = await src.resolveHref(h), el = r && docs[r.index] && r.anchor(docs[r.index]);
        if (!r || !docs[r.index]) { return ""; }
        if (!el || el === docs[r.index].body) { return "file" + r.index; }
        if (!targets.has(el)) { targets.set(el, "n" + (++idCount)); }
        return targets.get(el);
      } catch (e) { return ""; }
    }
    // Chapter names from the contents list
    var names = {};
    for (var t = 0; t < (src.toc || []).length; t++) {
      try { var at = await src.resolveHref(src.toc[t].href); if (at && !(at.index in names)) { names[at.index] = src.toc[t].label; } } catch (e) { /* skip it */ }
    }
    var flows = {};
    async function flowText(uri) {
      if (!(uri in flows)) { try { flows[uri] = src.mobi.decode(await src.loadFlow(parseInt(/kindle:flow:(\w+)/.exec(uri)[1], 32))); } catch (e) { flows[uri] = ""; } }
      return flows[uri];
    }
    for (i = 0; i < docs.length; i++) {
      if (!docs[i]) { continue; }
      var css = [];
      var sheets = Array.prototype.slice.call(docs[i].querySelectorAll("link[href^='kindle:flow']"));
      for (k = 0; k < sheets.length; k++) { css.push(await flowText(sheets[k].getAttribute("href"))); }
      docs[i].querySelectorAll("style").forEach(function (st) { css.push(st.textContent); });
      var body = await clean(docs[i], {
        css: css,
        image: async function (srcAttr, el) {
          var n = el.getAttribute("recindex") || el.getAttribute("hirecindex");
          if (n) { return record(Number(n)); }
          var e = /kindle:embed:(\w+)/.exec(srcAttr);
          if (e) { return record(parseInt(e[1], 32)); }
          if (/^kindle:flow/.test(srcAttr)) {
            var svg = await flowText(srcAttr), inner = /kindle:embed:(\w+)/.exec(svg);
            return inner ? record(parseInt(inner[1], 32)) : shelf.add(srcAttr, new TextEncoder().encode(svg));
          }
          return el.localName === "svg" ? shelf.add("svg" + Math.random(), new TextEncoder().encode(new XMLSerializer().serializeToString(el))) : "";
        },
        link: function (href, el) { var to = hrefs.get(el); return to ? "#" + to : safeUrl(href); },
        id: function (el) { return targets.get(el) || ""; }
      });
      var pics = body.querySelectorAll("img");
      if (i < 2 && !tidy(body.textContent) && pics.length === 1 && (!book.cover || pics[0].getAttribute("src") === book.cover)) { book.cover = book.cover || pics[0].getAttribute("src"); continue; }
      book.chapters.push({ id: "file" + i, title: names[i] || "", body: body });
      progress(0.35 + 0.65 * (i + 1) / docs.length, "Reading part " + (i + 1) + " of " + docs.length);
    }
    return book;
  }

  // ---------- FB2 ----------
  async function readFb2(bytes, progress) {
    var xml = parseXml(textOf(bytes));
    if (!xml || !byTag(xml, "FictionBook").length) { throw problem("This FB2 book is damaged and could not be opened."); }
    var shelf = new Shelf(), info = byTag(xml, "title-info")[0], bins = {};
    byTag(xml, "binary").forEach(function (b) { bins[b.getAttribute("id")] = b; });
    function picture(href) {
      var id = (href || "").replace(/^#/, "");
      return id in shelf.known ? shelf.add(id, null) : shelf.add(id, bins[id] ? fromBase64(bins[id].textContent) : null);
    }
    var one = function (n) { var e = byTag(info, n)[0]; return e ? tidy(e.textContent) : ""; };
    var book = { format: "fb2", title: one("book-title"), lang: one("lang"), images: shelf.images, cover: "", chapters: [],
      author: byTag(info, "author").map(function (a) { return tidy(["first-name", "middle-name", "last-name", "nickname"].map(function (n) { var e = byTag(a, n)[0]; return e ? e.textContent : ""; }).join(" ")); }).join(", ") };
    var coverImg = byTag(byTag(info, "coverpage")[0], "image")[0];
    if (coverImg) { book.cover = await picture(coverImg.getAttributeNS(XLINK, "href")); }
    var NAMES = { p: "p", v: "p", "text-author": "p", subtitle: "h3", emphasis: "i", strong: "b", strikethrough: "s", sub: "sub", sup: "sup", code: "code", epigraph: "blockquote", cite: "blockquote", poem: "blockquote",
      stanza: "div", table: "table", tr: "tr", td: "td", th: "th", section: "div", annotation: "div", date: "p" };
    var html = document.implementation.createHTMLDocument("");
    function change(from, to, depth) {   // FB2 tags to HTML tags
      Array.prototype.forEach.call(from.childNodes, function (n) {
        if (n.nodeType === 3 || n.nodeType === 4) { to.appendChild(html.createTextNode(n.data)); return; }
        if (n.nodeType !== 1) { return; }
        var t = n.localName, el;
        if (t === "title") {
          el = html.createElement("h" + Math.min(4, depth));
          Array.prototype.filter.call(n.children, function (p) { return p.localName === "p"; }).forEach(function (p, i) { if (i) { el.appendChild(html.createElement("br")); } change(p, el, depth); });
        } else if (t === "empty-line") { el = html.createElement("br"); }
        else if (t === "image") { el = html.createElement("img"); el.setAttribute("src", n.getAttributeNS(XLINK, "href") || ""); el.setAttribute("alt", n.getAttribute("alt") || ""); }
        else if (t === "a") { el = html.createElement("a"); el.setAttribute("href", n.getAttributeNS(XLINK, "href") || ""); change(n, el, depth); }
        else if (NAMES[t]) { el = html.createElement(NAMES[t]); change(n, el, depth + (t === "section" ? 1 : 0)); }
        else { change(n, to, depth); return; }
        if (n.getAttribute("id")) { el.id = n.getAttribute("id"); }
        to.appendChild(el);
      });
    }
    var bodies = byTag(xml, "body"), all = [];
    bodies.forEach(function (b) {
      var loose = null;
      Array.prototype.forEach.call(b.children, function (c) {
        if (c.localName === "section") { all.push({ from: [c], wrap: true }); loose = null; }
        else { if (!loose) { loose = { from: [] }; all.push(loose); } loose.from.push(c); }
      });
    });
    var wanted = {};
    byTag(xml, "a").forEach(function (a) { wanted[(a.getAttributeNS(XLINK, "href") || "").slice(1)] = 1; });
    for (var i = 0; i < all.length; i++) {
      var page = document.implementation.createHTMLDocument("");
      all[i].from.forEach(function (n) { var holder = n.ownerDocument.createElementNS(null, "x"); holder.appendChild(n.cloneNode(true)); change(holder, page.body, all[i].wrap ? 1 : 2); });
      book.chapters.push({ title: "", body: await clean(page, {
        image: function (src) { return picture(src); },
        link: function (h) { return h[0] === "#" ? "#" + idFor("fb2", h.slice(1)) : safeUrl(h); },
        id: function (el) { return el.id && wanted[el.id] ? idFor("fb2", el.id) : ""; }
      }) });
      progress((i + 1) / all.length, "Reading part " + (i + 1) + " of " + all.length);
    }
    return book;
  }

  // ---------- HTML and TXT ----------
  async function readHtml(bytes, progress) {
    var doc = parsePage(textOf(bytes)), shelf = new Shelf(), wanted = {}, css = [];
    doc.querySelectorAll('a[href^="#"]').forEach(function (a) { wanted[a.getAttribute("href").slice(1)] = 1; });
    doc.querySelectorAll("style").forEach(function (s) { css.push(s.textContent); });
    progress(0.3, "Reading the page");
    var author = doc.querySelector('meta[name="author" i]'), title = doc.querySelector("title");
    return { format: "html", title: (title && title.textContent) || "", author: author ? author.getAttribute("content") : "", lang: doc.documentElement.getAttribute("lang"), images: shelf.images, cover: "",
      chapters: [{ title: "", body: await clean(doc, {
        css: css,
        image: function (src, el) {
          if (el.localName === "svg") { return shelf.add("svg" + Math.random(), new TextEncoder().encode(new XMLSerializer().serializeToString(el))); }
          return /^data:image\/[\w+.-]+;base64,/.test(src) ? shelf.add(src, fromBase64(src.split(",")[1])) : Promise.resolve("");   // pictures in separate files were not given to us
        },
        link: function (h) { return h[0] === "#" ? "#" + idFor("html", h.slice(1)) : safeUrl(h); },
        id: function (el) { var v = el.id || el.getAttribute("name") || ""; return wanted[v] ? idFor("html", v) : ""; }
      }) }] };
  }

  var CJK = /[\u3000-\u30ff\u3400-\u9fff\uf900-\ufaff\uff00-\uffef]/;
  function glue(a, b) { return !a || CJK.test(a.slice(-1)) && CJK.test(b[0]) ? a + b : a + " " + b; }   // Chinese and Japanese lines join with no space
  var CHAPTER = /^(?:(?:chapter|part|book|section|letter|act|cap[i\u00ed]tulo|chapitre|kapitel)\s+(?:[\divxlc]+|[a-z-]+)\b.{0,70}|prologue|epilogue|introduction|preface|foreword|afterword|contents|\u7b2c.{1,8}[\u7ae0\u56de\u8282\u7bc0].{0,40})$/i;

  function readTxt(bytes) {
    var text = textOf(bytes).replace(/^\uFEFF/, "").replace(/\r\n?/g, "\n"), html = document.implementation.createHTMLDocument("");
    var gaps = (text.match(/\n[ \t]*\n/g) || []).length, lines = text.split("\n").length;
    var paras = gaps > lines / 40 ? text.split(/\n[ \t]*\n+/).map(function (p) {
      var ls = p.split("\n").map(function (l) { return l.replace(/\s+$/, ""); }).filter(Boolean);
      // Lines that are all short (a poem, an address) keep their line breaks; long lines were only wrapped
      var short = ls.length > 1 && ls.every(function (l) { return l.length < 50; });
      return short ? ls.map(function (l) { return l.trim(); }) : [ls.reduce(function (a, l) { return glue(a, l.trim()); }, "")];
    }) : text.split("\n").map(function (l) { return [l.trim()]; });
    var chapters = [], now = null;
    paras.forEach(function (ls) {
      if (!ls.length || !ls[0]) { return; }
      var head = ls.length <= 2 && CHAPTER.test(ls[0]);
      if (!now || head) { now = { title: head ? ls.join(" ") : "", body: html.createElement("div") }; chapters.push(now); }
      var el = html.createElement(head ? "h2" : "p");
      ls.forEach(function (l, i) { if (i) { el.appendChild(html.createElement("br")); } el.appendChild(html.createTextNode(l)); });
      now.body.appendChild(el);
    });
    var t = /^\s*Title:\s*(.+)$/m.exec(text.slice(0, 3000)), a = /^\s*Author:\s*(.+)$/m.exec(text.slice(0, 3000));   // Project Gutenberg files say these
    return { format: "txt", title: t ? t[1] : "", author: a ? a[1] : "", lang: CJK.test(text.slice(0, 5000)) ? "zh" : "en", images: {}, cover: "", chapters: chapters };
  }

  // ---------- PDF ----------
  // A PDF only stores letters at positions, so paragraphs and headings are worked out from the gaps, indents and text sizes.
  async function readPdf(bytes, progress) {
    var lib = await import(PDFJS + "pdf.min.mjs");
    lib.GlobalWorkerOptions.workerSrc = PDFJS + "pdf.worker.min.mjs";
    var doc;
    try { doc = await lib.getDocument({ data: bytes.slice(0), fontExtraProperties: true, cMapUrl: PDFJS + "cmaps/", cMapPacked: true, standardFontDataUrl: PDFJS + "standard_fonts/", wasmUrl: PDFJS + "wasm/", iccUrl: PDFJS + "iccs/" }).promise; }
    catch (e) {
      if (e && e.name === "PasswordException") { throw problem("This PDF is locked with a password. If you know the password, remove it first with the Unlock PDF tool, then try again.", true); }
      throw problem("This PDF is damaged and could not be opened.");
    }
    var info = {}; try { info = (await doc.getMetadata()).info || {}; } catch (e) { /* none */ }
    var shelf = new Shelf(), book = { format: "pdf", title: info.Title || "", author: info.Author || "", lang: info.Language || "", images: shelf.images, cover: "", chapters: [] };
    if (/^(untitled|microsoft word|.*\.(docx?|pdf|indd|qxd))/i.test(book.title)) { book.title = ""; }

    async function drawPage(page, size) {
      var one = page.getViewport({ scale: 1 }), vp = page.getViewport({ scale: size / Math.max(one.width, one.height) }), c = document.createElement("canvas");
      c.width = Math.floor(vp.width); c.height = Math.floor(vp.height);
      await page.render({ canvas: c, canvasContext: c.getContext("2d"), viewport: vp }).promise;
      return canvasBytes(c, "image/jpeg");
    }

    var pages = [], sizes = {}, edges = {}, n;
    for (n = 1; n <= doc.numPages; n++) {
      var page = await doc.getPage(n), view = page.getViewport({ scale: 1 }), content = await page.getTextContent(), ops = await page.getOperatorList();
      if (n === 1) { book.cover = await shelf.add("cover", await drawPage(page, 1400)); }
      var fonts = {}, lines = [], line = null, chars = 0, fontIds = Array.from(new Set(content.items.map(function (it) { return it.fontName; }).filter(Boolean)));
      for (var fi = 0; fi < fontIds.length; fi++) {   // the font's name says if it is bold or italic
        var fname = await pdfThing(page.commonObjs, fontIds[fi], 1500); fname = fname && fname.name || "";
        fonts[fontIds[fi]] = { b: /bold|black|heavy|semibold|demi/i.test(fname), i: /italic|oblique/i.test(fname) };
      }
      content.items.forEach(function (it) {
        if (!it.str) { return; }
        var t = lib.Util.transform(view.transform, it.transform), size = Math.hypot(t[2], t[3]) || 1, x = t[4], y = t[5];
        var w = it.width, blank = !it.str.trim();
        if (Math.abs(t[1]) > Math.abs(t[0])) { return; }   // sideways text (a stamp in the margin)
        if (line && Math.abs(y - line.y) < Math.max(size, line.size) * 0.55 && x > line.x2 - size * 2) {
          var gap = x - line.x2, lastRun = line.runs[line.runs.length - 1];
          if (gap > size * 0.18 && !/\s$/.test(lastRun.t) && !/^\s/.test(it.str)) { lastRun.t += " "; }
        } else {
          if (blank) { return; }
          line = { x: x, x2: x, y: y, size: size, runs: [], n: n }; lines.push(line);
        }
        if (!blank) { line.size = line.big && line.big >= it.str.length ? line.size : size; line.big = Math.max(line.big || 0, it.str.length); }
        var small = size < line.size * 0.78 && y < line.y - line.size * 0.15;
        line.runs.push({ t: it.str.replace(/[\u2e80-\u2fdf\ufb00-\ufb06]/g, function (ch) { return ch === "\u2ed3" ? "\u957f" : ch.normalize("NFKC"); }),   // joined letters (fi, fl) and look-alike Chinese characters
                          b: fonts[it.fontName].b, i: fonts[it.fontName].i, sup: small });
        line.x2 = Math.max(line.x2, x + w);
        chars += it.str.trim().length;
      });
      lines.forEach(function (l) {
        l.text = l.runs.map(function (r) { return r.t; }).join("");
        var s = Math.round(l.size * 2) / 2; sizes[s] = (sizes[s] || 0) + l.text.length;
        if (l.y < view.height * 0.15 || l.y > view.height * 0.87) { l.edge = l.text.replace(/\d+|\b[ivxlc]+\b/gi, "#").replace(/\s+/g, " ").trim(); edges[l.edge] = (edges[l.edge] || 0) + 1; }
      });
      // Pictures: follow the drawing commands to find where each one sits on the page
      var pics = [], stack = [], m = view.transform;
      for (var o = 0; o < ops.fnArray.length; o++) {
        var fn = ops.fnArray[o], args = ops.argsArray[o];
        if (fn === lib.OPS.save) { stack.push(m); } else if (fn === lib.OPS.restore) { m = stack.pop() || m; }
        else if (fn === lib.OPS.transform) { m = lib.Util.transform(m, args); }
        else if (fn === lib.OPS.paintFormXObjectBegin) { stack.push(m); if (args[0]) { m = lib.Util.transform(m, args[0]); } }
        else if (fn === lib.OPS.paintFormXObjectEnd) { m = stack.pop() || m; }
        else if (fn === lib.OPS.paintImageXObject) {
          var iw = Math.hypot(m[0], m[1]), ih = Math.hypot(m[2], m[3]);
          pics.push({ name: args[0], w: iw, h: ih, y: Math.min(m[5], m[5] + m[3], m[5] + m[1]) });
        }
      }
      var full = pics.some(function (p) { return p.w * p.h > view.width * view.height * 0.75; });
      var out = { n: n, lines: lines, pics: [], h: view.height };
      if (chars < 15 && (pics.length || ops.fnArray.length > 20)) {   // a scan or a full-page picture: keep the whole page as a picture
        if (n > 1 || doc.numPages === 1) { out.pics.push({ y: 0, key: await shelf.add("page" + n, await drawPage(page, 1600)) }); }
        out.lines = [];
      } else {
        for (var p = 0; p < pics.length; p++) {
          if (pics[p].w < 40 || pics[p].h < 40 || (full && pics[p].w * pics[p].h > view.width * view.height * 0.75)) { continue; }
          var key = await pdfPicture(page, pics[p].name, n);
          if (key) { out.pics.push({ y: pics[p].y, key: key }); }
        }
      }
      pages.push(out);
      page.cleanup();
      progress(0.9 * n / doc.numPages, "Reading page " + n + " of " + doc.numPages);
      await breathe();
    }

    function pdfThing(store, name, ms) {   // waits for PDF.js to finish loading a font or picture (null if it never does)
      return new Promise(function (resolve) { var t = setTimeout(function () { resolve(null); }, ms); try { store.get(name, function (v) { clearTimeout(t); resolve(v); }); } catch (e) { clearTimeout(t); resolve(null); } });
    }

    async function pdfPicture(page, name, n) {
      var store = /^g_/.test(name) ? page.commonObjs : page.objs, id = /^g_/.test(name) ? name : n + name;
      if (id in shelf.known) { return shelf.known[id]; }
      var im = await pdfThing(store, name, 4000);
      if (!im || !im.width || im.width < 24 || im.height < 24) { return ""; }
      var c = document.createElement("canvas"); c.width = im.width; c.height = im.height;
      var g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height);
      if (im.bitmap) { g.drawImage(im.bitmap, 0, 0); }
      else if (im.data) {
        var d = g.createImageData(im.width, im.height), px = im.width * im.height, s = im.data, j;
        if (im.kind === 3) { d.data.set(s.subarray(0, px * 4)); }
        else if (im.kind === 2) { for (j = 0; j < px; j++) { d.data[j * 4] = s[j * 3]; d.data[j * 4 + 1] = s[j * 3 + 1]; d.data[j * 4 + 2] = s[j * 3 + 2]; d.data[j * 4 + 3] = 255; } }
        else { var row = (im.width + 7) >> 3; for (j = 0; j < px; j++) { var xx = j % im.width, yy = (j / im.width) | 0, on = s[yy * row + (xx >> 3)] >> (7 - (xx & 7)) & 1 ? 255 : 0; d.data[j * 4] = d.data[j * 4 + 1] = d.data[j * 4 + 2] = on; d.data[j * 4 + 3] = 255; } }
        g.putImageData(d, 0, 0);
      } else { return ""; }
      return shelf.add(id, await canvasBytes(c, "image/jpeg"));
    }

    // The most common text size is the body text. Bigger lines are headings.
    var body = Number(Object.keys(sizes).sort(function (a, b) { return sizes[b] - sizes[a]; })[0]) || 12;
    var often = Math.max(3, doc.numPages * 0.2);
    var html = document.implementation.createHTMLDocument(""), blocks = [], gaps = {};
    pages.forEach(function (pg) {
      pg.lines = pg.lines.filter(function (l) { return !(l.edge !== undefined && (edges[l.edge] >= often || /^[\s\-\u2013|.#]*$/.test(l.edge))); });   // running headers and page numbers
      pg.lines.forEach(function (l, i) { var b = pg.lines[i - 1]; if (b && Math.abs(l.size - body) < 1 && l.y > b.y) { var g = Math.round((l.y - b.y) / body * 10) / 10; gaps[g] = (gaps[g] || 0) + 1; } });
    });
    var normalGap = Number(Object.keys(gaps).sort(function (a, b) { return gaps[b] - gaps[a]; })[0]) || 1.2;
    // Does this PDF show new paragraphs with a gap or an indent? If so, a full stop at the end of a short line does not mean much.
    var all = 0, marked = 0;
    pages.forEach(function (pg) { pg.lines.forEach(function (l, i) { var b = pg.lines[i - 1]; if (b && Math.abs(l.size - body) < 1 && l.y > b.y) { all++; if ((l.y - b.y) / body > normalGap * 1.35 || (l.x > b.x + body * 0.7 && l.x < b.x + body * 4)) { marked++; } } }); });
    var clear = marked > all * 0.04;
    pages.forEach(function (pg) {
      var lefts = {}, right = 0;
      pg.lines.forEach(function (l) { if (Math.abs(l.size - body) < 1) { var k = Math.round(l.x / 3); lefts[k] = (lefts[k] || 0) + 1; right = Math.max(right, l.x2); } });
      var left = 3 * Number(Object.keys(lefts).sort(function (a, b) { return lefts[b] - lefts[a]; })[0] || 0), before = null, pics = pg.pics.slice();
      pg.lines.forEach(function (l) {
        while (pics.length && pics[0].y < l.y - l.size) { blocks.push({ img: pics.shift().key, n: pg.n }); before = null; }
        var text = l.text.trim(), allBold = l.runs.every(function (r) { return r.b || !r.t.trim(); });
        var level = l.size > body * 1.6 ? 1 : l.size > body * 1.15 ? 2 : allBold && text.length < 90 && !/[.,;:]$/.test(text) ? 3 : 0;
        if (text.length > 200) { level = 0; }
        var prev = blocks[blocks.length - 1], join = false;
        if (prev && !prev.img && prev.level === level) {
          var bullet = /^([\u2022\u25cf\u25aa\u25e6\u2023\u00b7*\u2013-]|\(?\d{1,3}[.)]|[a-z][.)])\s/.test(text);
          if (level) { join = before && l.y > before.y && l.y - before.y < l.size * 1.7 && !(level === 3 && before.x2 < right * 0.6); }
          else if (!before) { join = pg.n > prev.n && !/[.!?\u201d"\u3002:]\s*$/.test(prev.end) && !bullet && l.x < left + body * 0.8; }   // the paragraph runs on from the page before
          else {
            var gap = (l.y - before.y) / body, indent = l.x > left + body * 0.7 && l.x > before.x + body * 0.7;
            var stop = before.x2 < left + (right - left) * 0.6 || !clear && before.x2 < right - body * 4 && /[.!?\u201d"\u2019:\u3002]\s*$/.test(before.text);
            join = !bullet && !indent && !stop && gap < normalGap * 1.35 && gap > -2 && !(l.y < before.y && /[.!?]\s*$/.test(before.text));
          }
        }
        if (join) {
          var r = prev.runs[prev.runs.length - 1];
          if (/[a-z\u00e0-\u00ff]-\s*$/.test(r.t) && /^[a-z\u00e0-\u00ff]/.test(text)) { r.t = r.t.replace(/-\s*$/, ""); }   // a word split over two lines
          else if (!(CJK.test(r.t.trim().slice(-1)) && CJK.test(text[0]))) { r.t = r.t.replace(/\s*$/, " "); }
          prev.runs = prev.runs.concat(l.runs); prev.end = l.text; prev.n = pg.n;
        } else { blocks.push({ level: level, runs: l.runs.slice(), end: l.text, n: pg.n, first: pg.n }); }
        before = l;
      });
      pics.forEach(function (p) { blocks.push({ img: p.key, n: pg.n }); });
    });

    // Chapters: from the PDF's own bookmarks if it has them, otherwise at the biggest headings
    var starts = {};
    try {
      var outline = await doc.getOutline() || [];
      if (outline.length === 1 && outline[0].items.length > 1) { outline = outline[0].items; }
      for (var q = 0; q < outline.length; q++) {
        var dest = typeof outline[q].dest === "string" ? await doc.getDestination(outline[q].dest) : outline[q].dest;
        if (dest && dest[0]) { var pn = typeof dest[0] === "number" ? dest[0] : await doc.getPageIndex(dest[0]); if (!starts[pn + 1]) { starts[pn + 1] = outline[q].title; } }
      }
    } catch (e) { starts = {}; }
    var useMarks = Object.keys(starts).length > 1, top = [1, 2].filter(function (lv) { return blocks.filter(function (b) { return b.level === lv; }).length > 1; })[0], now = null, done = {};
    blocks.forEach(function (b) {
      var at = b.first || b.n, fresh = useMarks ? starts[at] && !done[at] : b.level && b.level === top && now && tidy(now.body.textContent).length > 400;
      if (!now || fresh) { now = { title: useMarks && starts[at] ? starts[at] : "", body: html.createElement("div") }; done[at] = 1; book.chapters.push(now); }
      if (b.img) { var pEl = html.createElement("p"), im = html.createElement("img"); im.setAttribute("src", b.img); im.setAttribute("alt", "Picture from page " + b.n); pEl.appendChild(im); now.body.appendChild(pEl); return; }
      var el = html.createElement(b.level ? "h" + (b.level + 1) : "p");
      b.runs.reduce(function (list, r) { var z = list[list.length - 1]; if (z && z.b === r.b && z.i === r.i && z.sup === r.sup) { z.t += r.t; } else { list.push({ t: r.t, b: r.b, i: r.i, sup: r.sup }); } return list; }, []).forEach(function (r) {
        var node = html.createTextNode(r.t.replace(/[\u0000-\u001f\u00ad]/g, " "));
        [["sup", r.sup && r.t.trim()], ["i", r.i], ["b", r.b && !b.level]].forEach(function (w) { if (w[1]) { var x = html.createElement(w[0]); x.appendChild(node); node = x; } });
        el.appendChild(node);
      });
      now.body.appendChild(el);
    });
    if (!book.chapters.length && book.cover) { var only = html.createElement("div"), pic = html.createElement("img"); pic.setAttribute("src", book.cover); pic.setAttribute("alt", "Page 1"); only.appendChild(pic); book.chapters.push({ title: "", body: only }); }
    book.scanned = pages.filter(function (p) { return !p.lines.length; }).length > pages.length / 2;
    doc.loadingTask.destroy();
    return book;
  }

  // ---------- which kind of file is it? ----------
  async function open(file, bytes, progress) {
    var ext = (/\.([^.]+)$/.exec(file.name.toLowerCase()) || ["", ""])[1], book;
    var head = new TextDecoder("latin1").decode(bytes.subarray(0, 1024));
    if (!bytes.length) { throw problem("This file is empty."); }
    if (head.slice(60, 68) === "BOOKMOBI") { book = await readMobi(file, bytes, progress); book.kind = /^azw/.test(ext) ? "azw3" : "mobi"; }
    else if (head.indexOf("%PDF-") >= 0) { book = await readPdf(bytes, progress); }
    else if (head.slice(0, 2) === "PK") {
      var zip = openZip(bytes), fb2 = zip.names.filter(function (n) { return /\.fb2$/i.test(n); })[0];
      if (fb2) { book = await readFb2(await zip.read(fb2), progress); }
      else if (zip.names.some(function (n) { return /\.opf$/i.test(n); })) { book = await readEpub(zip, progress); }
      else { throw problem("This is a ZIP file, but there is no EPUB or FB2 book inside it."); }
    }
    else if (/<FictionBook/i.test(head)) { book = await readFb2(bytes, progress); }
    else if (/^(html?|xhtml)$/.test(ext) || /^\s*(<!doctype html|<html)/i.test(head)) { book = await readHtml(bytes, progress); }
    else if (/^(txt|text|md)$/.test(ext)) { book = readTxt(bytes); }
    else if (/^(kfx|azw\d?|kpf)$/.test(ext) || head.slice(0, 4) === "CONT" || head.slice(1, 8) === "DRMION\u00ee") { throw problem("This is a newer or locked Kindle file that this tool cannot open."); }
    else { throw problem("This tool cannot open that kind of file. Choose an EPUB, MOBI, AZW3, PDF, FB2, TXT or HTML file."); }
    book.kind = book.kind || book.format;
    return finish(book);
  }

  window.EbookRead = { open: open, breathe: breathe, redraw: redraw, tidy: tidy, CJK: CJK };
})();
