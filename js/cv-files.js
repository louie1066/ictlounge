/* CV Maker, part 2: the files. CvFiles.pdf(), .docx() and .txt() each return the bytes of a finished file.
   PDF: draws the shapes from js/cv-draw.js with pdf-lib. The words are real text (they can be searched, copied and read by job websites), in the
   font files from js/vendor/cv-fonts/, which js/vendor/fontkit.umd.min.js puts into the PDF. fontkit is loaded only when a PDF is made.
   Word: written from the details, not from the shapes, so it can be edited like any other document: real headings, bullets and links.
   A .docx file is a ZIP of XML files; h.makeZip (js/pdf-tools.js) packs it. Coloured panels are pictures behind the text in the page header. */
(function () {
  "use strict";
  var D = window.CvDraw, me = document.currentScript, FONTKIT = new URL("vendor/fontkit.umd.min.js", me ? me.src : location.href).href;

  function bytesOf(dataUrl) {
    var raw = atob(dataUrl.split(",")[1]), out = new Uint8Array(raw.length);
    for (var i = 0; i < raw.length; i++) { out[i] = raw.charCodeAt(i); }
    return out;
  }
  var kit = null;
  function loadFontkit() {
    if (!kit) {
      kit = new Promise(function (ok, no) {
        var s = document.createElement("script"); s.src = FONTKIT; s.onload = function () { ok(window.fontkit); };
        s.onerror = function () { kit = null; s.remove(); no(new Error("fontkit")); }; document.head.appendChild(s);
      });
    }
    return kit;
  }

  // ---------- PDF ----------
  async function pdf(res, d, o, tick) {
    var L = window.PDFLib, both = await Promise.all([D.loadFont(o.font), loadFontkit()]), doc = await L.PDFDocument.create();
    doc.registerFontkit(both[1]);
    var plain = await doc.embedFont(both[0][0], { subset: true }), bold = await doc.embedFont(both[0][1], { subset: true });
    var known = new Set(plain.getCharacterSet()), pics = {}, pen = document.createElement("canvas").getContext("2d");
    function col(hex) { return L.rgb(parseInt(hex.slice(1, 3), 16) / 255, parseInt(hex.slice(3, 5), 16) / 255, parseInt(hex.slice(5, 7), 16) / 255); }
    var name = D.clean(d.name) || "CV";
    doc.setTitle(name === "CV" ? "CV" : name + " - CV", { showInWindowTitleBar: true }); doc.setAuthor(name); doc.setCreator("Compute Lounge CV Maker"); doc.setLanguage("en-GB");
    for (var i = 0; i < res.pages.length; i++) {
      var page = doc.addPage([D.W, D.H]), all = res.pages[i].bg.concat(res.pages[i].fg), links = [];
      for (var k = 0; k < all.length; k++) {
        var s = all[k];
        if (s.t === "text") {
          if (Array.from(s.s).every(function (ch) { return known.has(ch.codePointAt(0)); })) {
            page.drawText(s.s, { x: s.x, y: D.H - s.y, size: s.size, font: s.bold ? bold : plain, color: col(s.color) });
          } else { await wordsAsPicture(page, s); }
          if (s.href) { links.push([s.x, D.H - s.y - s.size * 0.3, s.x + wide(s), D.H - s.y + s.size * 0.9, s.href]); }
        } else if (s.t === "rect" && !s.r) { page.drawRectangle({ x: s.x, y: D.H - s.y - s.h, width: s.w, height: s.h, color: col(s.fill) }); }
        else if (s.t === "rect") { page.drawSvgPath(D.roundPath(s), { x: 0, y: D.H, color: col(s.fill) }); }
        else if (s.t === "circle") { page.drawCircle({ x: s.cx, y: D.H - s.cy, size: s.r, color: col(s.fill), borderColor: col(s.stroke), borderWidth: s.sw }); }
        else if (s.t === "icon") { page.drawSvgPath(D.ICONS[s.name], { x: s.x, y: D.H - s.y, scale: s.size / 24, borderColor: col(s.color), borderWidth: 2, borderLineCap: L.LineCapStyle.Round }); }
        else {
          pics[s.src] = pics[s.src] || (/^data:image\/png/.test(s.src) ? await doc.embedPng(bytesOf(s.src)) : await doc.embedJpg(bytesOf(s.src)));
          page.drawImage(pics[s.src], { x: s.x, y: D.H - s.y - s.h, width: s.w, height: s.h });
        }
      }
      if (links.length) {
        page.node.set(L.PDFName.of("Annots"), doc.context.obj(links.map(function (l) {
          return doc.context.register(doc.context.obj({ Type: "Annot", Subtype: "Link", Rect: l.slice(0, 4), Border: [0, 0, 0], A: { Type: "Action", S: "URI", URI: L.PDFString.of(encodeURI(l[4]).replace(/%25/g, "%")) } }));
        })));
      }
      tick(0.3 + 0.6 * (i + 1) / res.pages.length, "Drawing page " + (i + 1));
    }
    function wide(s) { pen.font = D.css(o.font, 100, s.bold); return pen.measureText(s.s).width * s.size / 100; }
    // Letters that the font files do not have (such as Chinese, Arabic or emoji) are drawn by the browser and put in as a sharp picture.
    async function wordsAsPicture(page, s) {
      var k = 5, cv = document.createElement("canvas"), g = cv.getContext("2d"), up = s.size * 1.15, h = s.size * 1.6;
      g.font = D.css(o.font, s.size, s.bold); var w = g.measureText(s.s).width + 1;
      cv.width = Math.ceil(w * k); cv.height = Math.ceil(h * k); g.scale(k, k); g.font = D.css(o.font, s.size, s.bold); g.fillStyle = s.color; g.fillText(s.s, 0, up);
      page.drawImage(await doc.embedPng(bytesOf(cv.toDataURL("image/png"))), { x: s.x, y: D.H - s.y + up - cv.height / k, width: cv.width / k, height: cv.height / k });
    }
    return doc.save();
  }
  function hasPictures(res, font) {   // true if a PDF would need wordsAsPicture()
    return D.loadFont(font).then(function () { return res.pages.some(function (p) { return p.fg.some(function (s) { return s.t === "text" && /[^\u0000-\u024f\u02b0-\u02dd\u0300-\u0323\u0370-\u045f\u0490\u0491\u1ea0-\u1ef9\u2010-\u2026\u2030-\u203a\u20ac\u2116\u2122\u2212]/.test(s.s); }); }); });
  }

  // ---------- Word ----------
  function docx(res, d, o, h) {
    var info = res.info, tpl = info.tpl, fs = info.fs, W = D.W, H = D.H, font = D.FONTS[o.font].word, col = o.colour, BODY = fs(10.5), LH = BODY * 1.32, sc = info.scale * info.tight;
    var media = [], rels = [], headRels = [], idn = 1;
    function sp(n) { return n * sc; }
    function tw(n) { return Math.round(n * 20); }
    function x(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
    function hex(c) { return c.slice(1); }
    function addMedia(dataUrl, list) {
      var hit = media.filter(function (m) { return m.src === dataUrl; })[0];
      if (!hit) { hit = { src: dataUrl, name: "image" + (media.length + 1) + (/^data:image\/png/.test(dataUrl) ? ".png" : ".jpg") }; media.push(hit); }
      var rel = list.filter(function (r) { return r.target === "media/" + hit.name; })[0];
      if (!rel) { rel = { id: "rIdP" + (list.length + 1), type: "image", target: "media/" + hit.name }; list.push(rel); }
      return rel.id;
    }
    function graphic(rid, w, ht, alt) {
      var cx = Math.round(w * 12700), cy = Math.round(ht * 12700), id = idn++;
      return { cx: cx, cy: cy, pr: '<wp:docPr id="' + id + '" name="Picture ' + id + '" descr="' + x(alt) + '"/>', g: '<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:nvPicPr><pic:cNvPr id="' + id + '" name="Picture ' + id + '"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="' + rid + '"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="' + cx + '" cy="' + cy + '"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic>' };
    }
    function inline(dataUrl, w, ht, alt, down) {
      var g = graphic(addMedia(dataUrl, rels), w, ht, alt);
      return "<w:r>" + (down ? '<w:rPr><w:position w:val="-' + Math.round(down * 2) + '"/></w:rPr>' : "") + '<w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="' + g.cx + '" cy="' + g.cy + '"/>' + g.pr + "<wp:cNvGraphicFramePr/>" + g.g + "</wp:inline></w:drawing></w:r>";
    }
    function behind(colour, px, py, w, ht) {   // a block of colour behind the text, for the page header
      var cv = document.createElement("canvas"); cv.width = cv.height = 4; var c2 = cv.getContext("2d"); c2.fillStyle = colour; c2.fillRect(0, 0, 4, 4);
      var g = graphic(addMedia(cv.toDataURL("image/png"), headRels), w, ht, "");
      return '<w:r><w:drawing><wp:anchor distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="1" behindDoc="1" locked="0" layoutInCell="1" allowOverlap="1"><wp:simplePos x="0" y="0"/><wp:positionH relativeFrom="page"><wp:posOffset>' + Math.round(px * 12700) +
        '</wp:posOffset></wp:positionH><wp:positionV relativeFrom="page"><wp:posOffset>' + Math.round(py * 12700) + '</wp:posOffset></wp:positionV><wp:extent cx="' + g.cx + '" cy="' + g.cy + '"/><wp:effectExtent l="0" t="0" r="0" b="0"/><wp:wrapNone/>' + g.pr + "<wp:cNvGraphicFramePr/>" + g.g + "</wp:anchor></w:drawing></w:r>";
    }
    function run(text, st) {
      st = st || {};
      return "<w:r><w:rPr>" + (st.bold ? "<w:b/>" : "") + '<w:color w:val="' + hex(st.color || D.INK) + '"/>' + '<w:sz w:val="' + Math.round((st.size || BODY) * 2) + '"/>' + (st.shade ? '<w:shd w:val="clear" w:color="auto" w:fill="' + hex(st.shade) + '"/>' : "") + "</w:rPr>" +
        text.split("\t").map(function (t) { return t ? '<w:t xml:space="preserve">' + x(t) + "</w:t>" : ""; }).join("<w:tab/>") + "</w:r>";
    }
    function para(inner, st) {   // before, after, line, in, hang and tab are in points
      st = st || {};
      var b = st.border;
      return "<w:p><w:pPr>" + (st.style ? '<w:pStyle w:val="' + st.style + '"/>' : "") + (st.keep ? "<w:keepNext/>" : "") + (st.bullet ? '<w:numPr><w:ilvl w:val="0"/><w:numId w:val="' + st.bullet + '"/></w:numPr>' : "") +
        (b ? "<w:pBdr><w:" + b[0] + ' w:val="single" w:sz="' + b[1] + '" w:space="' + b[2] + '" w:color="' + hex(b[3]) + '"/></w:pBdr>' : "") +
        (st.tab ? '<w:tabs><w:tab w:val="right" w:pos="' + tw(st.tab) + '"/></w:tabs>' : "") +
        '<w:spacing w:before="' + tw(st.before || 0) + '" w:after="' + tw(st.after || 0) + '" w:line="' + tw(st.line || LH) + '" w:lineRule="' + (st.least ? "atLeast" : "exact") + '"/>' +
        (st.in || st.hang || st.right ? '<w:ind w:left="' + tw(st.in || 0) + '"' + (st.hang ? ' w:hanging="' + tw(st.hang) + '"' : "") + (st.right ? ' w:right="' + tw(st.right) + '"' : "") + "/>" : "") +
        (st.align ? '<w:jc w:val="' + st.align + '"/>' : "") + "</w:pPr>" + inner + "</w:p>";
    }
    function tiny() { return para("", { line: 1 }); }
    function table(widths, rows, st) {   // rows: lists of cells { xml, fill, left, right, top, bottom (padding), va, lineTop, lineLeft }
      st = st || {};
      return '<w:tbl><w:tblPr><w:tblW w:w="' + tw(widths.reduce(function (a, b) { return a + b; }, 0)) + '" w:type="dxa"/>' + (st.at ? '<w:tblInd w:w="' + tw(st.at) + '" w:type="dxa"/>' : '<w:tblInd w:w="0" w:type="dxa"/>') +
        '<w:tblLayout w:type="fixed"/><w:tblCellMar><w:left w:w="0" w:type="dxa"/><w:right w:w="0" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblGrid>' + widths.map(function (w) { return '<w:gridCol w:w="' + tw(w) + '"/>'; }).join("") + "</w:tblGrid>" +
        rows.map(function (cells) {
          return "<w:tr>" + (st.high ? '<w:trPr><w:trHeight w:val="' + tw(st.high) + '" w:hRule="atLeast"/></w:trPr>' : "") + cells.map(function (c, i) {
            var edges = (c.lineTop ? '<w:top w:val="single" w:sz="4" w:space="0" w:color="' + hex(D.LINE) + '"/>' : "") + (c.lineLeft ? '<w:left w:val="single" w:sz="4" w:space="0" w:color="' + hex(D.LINE) + '"/>' : "");
            return '<w:tc><w:tcPr><w:tcW w:w="' + tw(widths[i]) + '" w:type="dxa"/>' + (edges ? "<w:tcBorders>" + edges + "</w:tcBorders>" : "") + (c.fill ? '<w:shd w:val="clear" w:color="auto" w:fill="' + hex(c.fill) + '"/>' : "") +
              '<w:tcMar><w:top w:w="' + tw(c.top || 0) + '" w:type="dxa"/><w:left w:w="' + tw(c.left || 0) + '" w:type="dxa"/><w:bottom w:w="' + tw(c.bottom || 0) + '" w:type="dxa"/><w:right w:w="' + tw(c.right || 0) + '" w:type="dxa"/></w:tcMar>' + (c.va ? '<w:vAlign w:val="' + c.va + '"/>' : "") + "</w:tcPr>" + (c.xml || tiny()) + "</w:tc>";
          }).join("") + "</w:tr>";
        }).join("") + "</w:tbl>";
    }
    function linked(inner, href) {
      if (!href) { return inner; }
      var rel = rels.filter(function (r) { return r.target === href; })[0];
      if (!rel) { rel = { id: "rIdL" + (rels.length + 1), type: "hyperlink", target: href, out: true }; rels.push(rel); }
      return '<w:hyperlink r:id="' + rel.id + '">' + inner + "</w:hyperlink>";
    }
    var iconCache = {};
    function icon(name, colour, size) {
      var key = name + colour;
      if (!iconCache[key]) {
        var cv = document.createElement("canvas"); cv.width = cv.height = 96; var g = cv.getContext("2d"); g.scale(4, 4); g.strokeStyle = colour; g.lineWidth = 2; g.lineJoin = g.lineCap = "round"; g.stroke(new Path2D(D.ICONS[name])); iconCache[key] = cv.toDataURL("image/png");
      }
      return inline(iconCache[key], size, size, "", 1.5);
    }

    // ink: the colours to use on this part of the page. w: how wide the text is. first: the first heading in a table cell (no space above, and no
    // "keep with next", which can push the whole table to the next page).
    function heading(title, ink, w, first) {
      var st = ink.head || tpl.hs, size = fs(12.5), line = size * 1.32, up = first ? 0 : sp(13), big = fs(13.5);
      if (st === "rule") { return para(run(title.toUpperCase(), { size: size, bold: true, color: col }), { style: "Heading1", keep: !first, before: up, after: sp(5), line: line, border: ["bottom", 8, 1, col] }); }
      if (st === "centre") { return para(run(title.toUpperCase(), { size: size, bold: true, color: col }), { style: "Heading1", keep: !first, before: up, after: sp(5), line: line, align: "center", border: ["bottom", 6, 1, col] }); }
      if (st === "pill") { return para(run("\u00a0\u00a0" + title + "\u00a0\u00a0", { size: size, bold: true, color: "#ffffff", shade: col }), { style: "Heading1", keep: !first, before: up, after: sp(8), line: line }); }
      if (st === "bar") { return para(run(title, { size: big, bold: true, color: col }), { style: "Heading1", keep: !first, before: up, after: sp(4), line: line, in: 10, border: ["left", 24, 7, col] }); }
      if (st === "over") { return para(run(title, { size: big, bold: true, color: col }), { style: "Heading1", keep: !first, before: up, after: sp(3), line: big * 1.32, border: ["top", 16, 4, col], right: Math.max(0, w - 130) }); }
      if (st === "block") { return para(run(title, { size: size, bold: true, color: col }), { style: "Heading1", keep: !first, before: up, after: sp(4), line: line, in: 13, border: ["left", 48, 7, col] }); }
      if (st === "trail") { return para(run(title, { size: big, bold: true, color: col }), { style: "Heading1", keep: !first, before: up, after: sp(5), line: big * 1.32, border: ["bottom", 6, 1, D.mix(col, "#ffffff", 0.55)] }); }
      if (st === "short") { return para(run(title, { size: fs(14), bold: true, color: col }), { style: "Heading1", keep: !first, before: up, after: sp(6), line: fs(14) * 1.32, align: "center", in: (w - 150) / 2, right: (w - 150) / 2, border: ["bottom", 10, 1, col] }); }
      if (st === "plain") { return para(run(title, { size: fs(15), bold: true, color: col }), { style: "Heading1", keep: !first, before: up, after: sp(3), line: fs(15) * 1.32 }); }
      if (st === "top") { return para(run(title.toUpperCase(), { size: fs(11.5), bold: true, color: col }), { style: "Heading1", keep: !first, before: up, after: sp(4), line: fs(11.5) * 1.32, border: ["top", 8, 4, col] }); }
      if (st === "margin") { return para(run(title, { size: size, bold: true, color: col }), { style: "Heading1", line: LH }); }
      return para(run(title, { size: big, bold: true, color: ink.accent || col }), { style: "Heading1", keep: !first, before: up, after: sp(5), line: big * 1.32, border: ["bottom", 4, 1, ink.rule || D.LINE] });
    }
    function bullet(text, ink, st) { return para(run(text, { color: ink.main }), Object.assign({ style: "ListParagraph", bullet: ink.light ? 2 : 1, in: 12, hang: 10, after: sp(1) }, st)); }
    function sectionBody(s, ink, w, narrow) {
      var out = "", centre = tpl.skills === "join";
      if (s.type === "para") { return s.paras.map(function (p, i) { return para(run(p, { color: ink.main }), { before: i ? sp(3) : 0, align: centre && s.key === "interests" ? "center" : "" }); }).join(""); }
      if (s.type === "entries" && tpl.dates) {   // a table with the dates on the left
        return table([tpl.dates, w - tpl.dates], s.entries.map(function (e, i) {
          var sub = e.title ? e.org : "", up = i ? sp(6) : 0, line = fs(11.5) * 1.32;
          return [{ xml: para(run(e.dates, { color: D.SOFT }), { line: line }), top: up, right: 14 }, { top: up, xml: para(run(e.title || e.org, { size: fs(11.5), bold: true }), { line: line }) + (sub ? para(run(sub, { color: D.SOFT }), { after: sp(1.5) }) : "") + e.points.map(function (p) { return bullet(p, ink); }).join("") }];
        })) + tiny();
      }
      if (s.type === "entries") {
        s.entries.forEach(function (e, i) {
          var top = e.title || e.org, sub = e.title ? e.org : "", rail = tpl.rail ? ["left", 12, 8, D.mix(col, "#ffffff", 0.5)] : null, off = rail ? 12 : 0, up = i ? sp(6) : 0;
          if (narrow && e.dates) { sub = sub ? sub + "  |  " + e.dates : e.dates; }
          out += para(run(top, { size: fs(11.5), bold: true }) + (!narrow && e.dates ? run("\t" + e.dates, { color: D.SOFT }) : ""), { keep: true, before: up, line: fs(11.5) * 1.32, tab: narrow ? 0 : w, in: off, border: rail });
          if (sub) { out += para(run(sub, { color: D.SOFT }), { keep: e.points.length > 0, after: sp(1.5), in: off, border: rail }); }
          e.points.forEach(function (p, k) { out += bullet(p, ink, Object.assign({ keep: k === e.points.length - 2 }, rail ? { in: off + 12, hang: 12, border: rail } : {})); });
        });
        return out;
      }
      if (centre) { return para(run(s.items.join("  \u2022  "), { color: ink.main }), { align: "center" }); }
      if (!narrow && !ink.stack && (s.key === "skills" || s.key === "languages" || (s.key === "personal" && tpl.skills !== "chips"))) {
        if (tpl.skills === "chips") { return para(s.items.map(function (t) { return run("\u00a0\u00a0" + t.replace(/ /g, "\u00a0") + "\u00a0\u00a0", { shade: info.tint }); }).join(run("  ")), { line: LH + sp(5) }); }
        var n = Math.min(3, s.items.length), rows = [], long = Math.max.apply(null, s.items.map(function (t) { return t.length; }));
        if (long * BODY * 0.52 + 24 > w / n) { n = long * BODY * 0.52 + 24 > w / 2 ? 1 : 2; }
        if (n > 1) {
          for (var i = 0; i < s.items.length; i += n) { rows.push([0, 1, 2].slice(0, n).map(function (k) { return { xml: s.items[i + k] ? bullet(s.items[i + k], ink) : "" }; })); }
          return table([0, 1, 2].slice(0, n).map(function () { return w / n; }), rows) + tiny();
        }
      }
      return s.items.map(function (t, i) { return bullet(t, ink, { keep: i === s.items.length - 2 }); }).join("");
    }
    var con = D.contacts(d), pic = o.photo && o.photo[tpl.photo], role = D.clean(d.role), name = D.clean(d.name) || "Your name", nameSize = info.name || fs(28);
    function contactRow(ink, align) {
      var size = fs(10);
      if (!con.length) { return ""; }
      return (info.rows || [con]).filter(function (r) { return r.length; }).map(function (row, n) { return para(row.map(function (it) {
        return (o.icons ? icon(it.icon, ink.accent || col, size + 1) : "") + linked(run((o.icons ? "\u00a0" : "") + it.text, { size: size, color: ink.main }), it.href);
      }).join(run(o.icons ? "    " : "  |  ", { size: size, color: ink.main })), { before: n ? 0 : sp(4), line: size * 1.5, least: true, align: align }); }).join("");
    }
    function contactStack(ink) {
      var size = fs(10);
      return con.map(function (it) {
        var ic = o.icons ? size + 7 : 0, room = (tpl.panel ? tpl.panel.w - 40 : tpl.split) - ic - 2, fit = size;   // a little smaller, if that keeps it on one line
        while (fit > size * 0.86 && D.width(o.font, it.text, fit) > room) { fit -= 0.5; }
        if (D.width(o.font, it.text, fit) > room) { fit = size; }
        return para((o.icons ? icon(it.icon, ink.accent || col, size + 1.5) : "") + linked(run((o.icons ? "\t" : "") + it.text, { size: fit, color: ink.main }), it.href), { after: sp(4.5), line: size * 1.32, least: true, in: ic, hang: ic });
      }).join("");
    }
    function names(ink, align) {
      return para(run(name, { size: nameSize, bold: true, color: ink.name || col }), { style: "Title", line: nameSize * 1.16, align: align }) + (role ? para(run(role, { size: fs(14), color: ink.role || D.SOFT }), { line: fs(14) * 1.32, align: align }) : "");
    }
    function photo(size, align) { return para(inline(pic, size, size, "Photo of " + name), { line: 12, least: true, align: align }); }
    function block(list, ink, w, narrow, first) { return list.map(function (s, i) { return heading(s.title, ink, w, first && !i) + sectionBody(s, ink, w, narrow); }).join(""); }

    var all = D.sections(d, o, tpl), main = all.filter(function (s) { return D.SIDE.indexOf(s.key) < 0; }), side = all.filter(function (s) { return D.SIDE.indexOf(s.key) >= 0; });
    var body = "", head = "", firstHead = null, m = { top: 40, bottom: 44, left: 46, right: 46 }, footRight = 0, footLeft = 0, full = W - 92, PH = info.pic || 88;
    if (tpl.panel) {
      var left = tpl.panel.side === "left", pw = tpl.panel.w, mw = W - pw - 26 - 40, sw = pw - 40;
      var ink = tpl.panel.dark ? { main: "#ffffff", accent: "#ffffff", rule: D.mix(info.dark, "#ffffff", 0.45), head: "line", light: true } : { head: "line", rule: D.mix(col, "#ffffff", 0.55) };
      ink.stack = true;
      head = behind(tpl.panel.dark ? info.dark : info.tint, left ? 0 : W - pw, 0, pw, H);
      var sideXml = (pic ? photo(PH, "center") : "") + (con.length ? heading("Contact", ink, sw, !pic) + contactStack(ink) : "") + block(side, ink, sw, true, !pic && !con.length);
      var mainXml = names({}, "") + block(main, {}, mw, true);
      m.left = left ? 22 : 40; m.right = left ? 40 : 18; if (left) { footLeft = pw + 4; } else { footRight = pw + 8; }
      body = table(left ? [sw + 44, mw] : [mw + 48, sw], [left ? [{ xml: sideXml, right: 44 }, { xml: mainXml }] : [{ xml: mainXml, right: 48 }, { xml: sideXml }]]);
    } else if (tpl.head === "banner") {
      var white = { main: "#ffffff", accent: "#ffffff", name: "#ffffff", role: "#ffffff" }, lw = full - tpl.split - 30;
      firstHead = behind(col, 0, 0, W, info.band); m.top = 28;
      var words = names(white, "") + contactRow(white, "");
      body = table(pic ? [full - PH - 20, PH + 20] : [full], [pic ? [{ xml: words }, { xml: photo(PH, "right") }] : [{ xml: words }]], { high: info.band - 28 + 8 }) + tiny() +
        table([lw + 15, tpl.split + 15], [[{ xml: block(main, {}, lw, true, true), right: 15 }, { xml: block(side, { stack: true }, tpl.split, true, true), left: 15, lineLeft: side.length > 0 }]]);
    } else {
      var tint = tpl.head === "tint", dark = tpl.id === "timeline" ? { name: D.INK, role: col } : {}, pad = tint ? 14 : 0;
      if (tpl.head === "centre") { body = (pic ? photo(PH, "center") : "") + names({}, "center") + contactRow({}, "center"); }
      else {
        var text = names(dark, "") + (tpl.split ? "" : contactRow({}, ""));
        if (pic || tint) {
          var cell = { xml: text, left: pad, top: tint ? 10 : 0, bottom: tint ? 10 : 0, fill: tint ? info.tint : "", va: "center" };
          body = table(pic ? [full - PH - 18 - pad, PH + 18 + pad] : [full], [pic ? [cell, { xml: photo(PH, "right"), right: pad, top: cell.top, bottom: cell.bottom, fill: cell.fill, va: "center" }] : [cell]]) + tiny();
        } else { body = text; }
      }
      if (tpl.stripe) { head = behind(col, 0, 0, tpl.stripe, H); }
      if (tpl.split) {
        var wide = full - tpl.split - 30, thin = { stack: true };
        body += para("", { line: 8 }) + table([tpl.split + 15, wide + 15], [[{ xml: (con.length ? heading("Contact", thin, tpl.split, true) + contactStack(thin) : "") + block(side, thin, tpl.split, true, !con.length), right: 15 }, { xml: block(main, {}, wide, true, true), left: 15, lineLeft: true }]]);
      } else if (tpl.hs === "margin") {
        head = behind(col, 0, 0, W, 9);
        body += para("", { line: 8 }) + table([126, full - 126], all.map(function (s) { return [{ xml: heading(s.title, {}, 112, true), right: 14, top: sp(9), bottom: sp(9), lineTop: true }, { xml: sectionBody(s, {}, full - 126, false), top: sp(9), bottom: sp(9), lineTop: true }]; }));
      } else { body += block(all, {}, full, false); }
    }
    if (/<\/w:tbl>$/.test(body)) { body += tiny(); }   // Word needs a paragraph after the last table

    var NS = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"';
    var XML = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n', REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/", parts = [];
    function add(file, text) { parts.push({ name: file, bytes: typeof text === "string" ? new TextEncoder().encode(XML + text) : text }); }
    function relFile(list) { return '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' + list.map(function (r) { return '<Relationship Id="' + r.id + '" Type="' + REL + r.type + '" Target="' + x(r.target) + '"' + (r.out ? ' TargetMode="External"' : "") + "/>"; }).join("") + "</Relationships>"; }
    var edge = tpl.frame ? '<w:pgBorders w:offsetFrom="page">' + ["top", "left", "bottom", "right"].map(function (e) { return "<w:" + e + ' w:val="single" w:sz="10" w:space="16" w:color="' + hex(col) + '"/>'; }).join("") + "</w:pgBorders>" : "";   // the thin line round the page
    function field(code) {   // a page number that Word works out
      var look = '<w:r><w:rPr><w:color w:val="' + hex(D.SOFT) + '"/><w:sz w:val="17"/></w:rPr>';
      return look + '<w:fldChar w:fldCharType="begin"/></w:r>' + look + '<w:instrText xml:space="preserve"> ' + code + ' </w:instrText></w:r>' + look + '<w:fldChar w:fldCharType="separate"/></w:r>' + look + "<w:t>1</w:t></w:r>" + look + '<w:fldChar w:fldCharType="end"/></w:r>';
    }
    var foot = res.pages.length > 1 ? run((D.clean(d.name) ? D.clean(d.name) + "  |  " : "") + "Page ", { size: 8.5, color: D.SOFT }) + field("PAGE") + run(" of ", { size: 8.5, color: D.SOFT }) + field("NUMPAGES") : "";
    var headPara = function (inner) { return '<w:hdr ' + NS + ">" + para(inner, { line: 1 }) + "</w:hdr>"; };
    add("[Content_Types].xml", '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Default Extension="png" ContentType="image/png"/><Default Extension="jpg" ContentType="image/jpeg"/>' +
      [["document", "document.main"], ["styles", "styles"], ["numbering", "numbering"], ["settings", "settings"], ["header1", "header"], ["header2", "header"], ["footer1", "footer"]].map(function (p) { return '<Override PartName="/word/' + p[0] + '.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.' + p[1] + '+xml"/>'; }).join("") +
      '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/></Types>');
    add("_rels/.rels", '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="' + REL + 'officeDocument" Target="word/document.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/></Relationships>');
    add("docProps/core.xml", '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>' + x(name + " - CV") + "</dc:title><dc:creator>" + x(name) + "</dc:creator></cp:coreProperties>");
    add("word/document.xml", "<w:document " + NS + "><w:body>" + body + '<w:sectPr><w:headerReference w:type="default" r:id="rIdH1"/><w:headerReference w:type="first" r:id="rIdH2"/><w:footerReference w:type="default" r:id="rIdF1"/><w:footerReference w:type="first" r:id="rIdF1"/><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="' + tw(m.top) + '" w:right="' + tw(m.right) + '" w:bottom="' + tw(m.bottom) + '" w:left="' + tw(m.left) + '" w:header="0" w:footer="' + tw(tpl.frame ? 24 : 18) + '" w:gutter="0"/>' + edge + '<w:titlePg/></w:sectPr></w:body></w:document>');
    rels.push({ id: "rIdS", type: "styles", target: "styles.xml" }, { id: "rIdN", type: "numbering", target: "numbering.xml" }, { id: "rIdT", type: "settings", target: "settings.xml" }, { id: "rIdH1", type: "header", target: "header1.xml" }, { id: "rIdH2", type: "header", target: "header2.xml" }, { id: "rIdF1", type: "footer", target: "footer1.xml" });
    add("word/_rels/document.xml.rels", relFile(rels));
    add("word/header1.xml", headPara(head)); add("word/header2.xml", headPara(firstHead || head));
    add("word/_rels/header1.xml.rels", relFile(headRels)); add("word/_rels/header2.xml.rels", relFile(headRels));
    add("word/footer1.xml", "<w:ftr " + NS + ">" + para(foot, { line: 12, align: "right", right: footRight, in: footLeft }) + "</w:ftr>");
    add("word/settings.xml", '<w:settings xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:compat><w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat></w:settings>');
    add("word/numbering.xml", '<w:numbering xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">' + [col, "#ffffff"].map(function (c, i) { return '<w:abstractNum w:abstractNumId="' + i + '"><w:multiLevelType w:val="hybridMultilevel"/><w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="\u2022"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="240" w:hanging="200"/></w:pPr><w:rPr><w:rFonts w:ascii="' + font + '" w:hAnsi="' + font + '"/><w:color w:val="' + hex(c) + '"/></w:rPr></w:lvl></w:abstractNum>'; }).join("") + '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num><w:num w:numId="2"><w:abstractNumId w:val="1"/></w:num></w:numbering>');
    function style(id, label, extra, level) { return '<w:style w:type="paragraph" w:styleId="' + id + '"><w:name w:val="' + label + '"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/><w:pPr>' + (level === undefined ? "" : '<w:outlineLvl w:val="' + level + '"/>') + "</w:pPr><w:rPr>" + extra + "</w:rPr></w:style>"; }
    add("word/styles.xml", '<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="' + font + '" w:hAnsi="' + font + '" w:cs="' + font + '"/><w:sz w:val="' + Math.round(BODY * 2) + '"/><w:lang w:val="en-GB"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults><w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>' +
      style("Title", "Title", "<w:b/>") + style("Heading1", "heading 1", '<w:b/><w:color w:val="' + hex(col) + '"/>', 0) + style("ListParagraph", "List Paragraph", "") + "</w:styles>");
    media.forEach(function (f) { add("word/media/" + f.name, bytesOf(f.src)); });
    return h.makeZip(parts);
  }

  // ---------- plain text ----------
  function txt(d, o) {
    var tpl = D.TEMPLATES.filter(function (t) { return t.id === o.template; })[0], out = [D.clean(d.name).toUpperCase(), D.clean(d.role)].filter(Boolean);
    D.contacts(d).forEach(function (c) { out.push(c.label + ": " + (c.bare || c.text)); });
    D.sections(d, o, tpl).forEach(function (s) {
      out.push("", s.title.toUpperCase());
      if (s.type === "para") { out = out.concat(s.paras); }
      else if (s.type === "list") { s.items.forEach(function (i) { out.push("- " + i); }); }
      else { s.entries.forEach(function (e, i) { if (i) { out.push(""); } out.push(e.title || e.org); var sub = [e.title ? e.org : "", e.dates].filter(Boolean).join(" | "); if (sub) { out.push(sub); } e.points.forEach(function (p) { out.push("- " + p); }); }); }
    });
    return new TextEncoder().encode(out.join("\r\n") + "\r\n");
  }

  window.CvFiles = { pdf: pdf, docx: docx, txt: txt, bytesOf: bytesOf, hasPictures: hasPictures };
})();
