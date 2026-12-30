/* Flash Card Builder, part 4: the other files (tools/flash-cards.html). The PDF is made in js/flash-print.js.
   1. PowerPoint (PptxGenJS)   2. PNG pictures in a ZIP (JSZip)   3. CSV for Anki, and the text to paste into Quizlet
   The libraries are fetched only when one of these files is made. */
(function () {
  "use strict";
  const P = window.FlashPrint, make = window.FlashMake, IN = 72;   // points in an inch
  const plain = (s) => String(s || "").replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\ufffe\uffff]/g, "");   // signs that would break an Office file
  const zipLib = () => P.script("../file-to-pdf/vendor/jszip.min.js", () => window.JSZip), pause = () => new Promise((r) => setTimeout(r, 0));

  /* ---------- 1. PowerPoint. Every card is a shape with text boxes on it, so all the words can be changed. ---------- */
  // d.slides: "sheets" gives the same pages as the PDF, "cards" gives one side of a card on each slide.
  async function pptx(cards, d, title, progress) {
    await zipLib(); const Pptx = await P.script("vendor/pptxgenjs/pptxgen.min.js", () => window.PptxGenJS);
    await P.ready(cards, d.font);
    const g = P.page(d), doc = new Pptx(), single = d.slides === "cards", zoom = single ? (10 * IN) / g.w : 1, hex = (c) => c.slice(1).toUpperCase(), face = P.FONTS[d.font].word;
    doc.defineLayout({ name: "CARDS", width: (single ? g.w * zoom : g.W) / IN, height: (single ? g.h * zoom : g.H) / IN }); doc.layout = "CARDS"; doc.title = plain(title); doc.author = doc.company = "Compute Lounge";
    function put(slide, cell) {
      const s = P.scene(cards[cell.i], cell.side, d, cell.w, cell.h), turn = cell.turned ? 180 : 0;
      // Where a box inside the card goes on the slide. On an upside-down card each box is turned around the middle of the card.
      const at = (x, y, w, h) => ({ x: ((cell.x + (turn ? cell.w - x - w : x)) * zoom) / IN, y: ((cell.y + (turn ? cell.h - y - h : y)) * zoom) / IN, w: (w * zoom) / IN, h: (h * zoom) / IN, rotate: turn });
      const line = s.border && { color: hex(s.border.color), width: s.border.width * zoom, dashType: s.border.style === "dashed" ? "dash" : "solid" };
      const box = (o) => { const w = s.w - o * 2, h = s.h - o * 2, r = Math.max(0, s.radius - o); return Object.assign(at(o, o, w, h), r ? { rectRadius: (r * zoom) / IN } : {}); }, kind = s.radius ? doc.ShapeType.roundRect : doc.ShapeType.rect;
      slide.addShape(kind, Object.assign(box(s.border ? s.border.width / 2 : 0), { fill: { color: hex(s.fill) } }, line ? { line: line } : {}));
      if (line && s.border.style === "double") slide.addShape(kind, Object.assign(box(s.border.width * 3), { line: line }));
      const words = { fontFace: face, margin: 0, fit: "none" };
      for (const i of s.items) {
        if (i.t === "mark") slide.addImage(Object.assign(at(i.x, i.y, i.w, i.h), { data: P.markPicture(i.color), altText: "Compute Lounge" }));
        if (i.t === "img") slide.addImage(Object.assign(at(i.x, i.y, i.w, i.h), { data: i.src, altText: plain(i.alt) || "Picture" }));
        if (i.role === "label") slide.addText(plain(i.text), Object.assign(at(i.x, i.y - i.size, s.w - i.x * 2, i.size * 1.4), words, { fontSize: i.size * zoom, bold: true, color: hex(i.color), valign: "top" }));
      }
      if (s.box.text) slide.addText(plain(s.box.text), Object.assign(at(s.box.x, s.box.y, s.box.w, s.box.h), words, { fontSize: Math.round(s.size * zoom * 10) / 10, bold: s.box.bold, color: hex(d.ink), align: s.box.left ? "left" : "center", valign: "middle" }));
    }
    if (single) for (let i = 0; i < cards.length; i++) { for (const side of ["front", "back"]) { const slide = doc.addSlide(); put(slide, { i: i, side: side, x: 0, y: 0, w: g.w, h: g.h }); } progress(((i + 1) / cards.length) * 0.8); await pause(); }
    else {
      const list = P.sheets(cards.length, d);
      for (let n = 0; n < list.length; n++) {
        const slide = doc.addSlide();
        P.guides(d, list[n]).forEach((l) => slide.addShape(doc.ShapeType.line, { x: l[0] / IN, y: l[1] / IN, w: (l[2] - l[0]) / IN, h: (l[3] - l[1]) / IN, line: { color: "9A9A9A", width: 0.6, dashType: l[4] ? "sysDot" : "dash" } }));
        list[n].cells.forEach((c) => put(slide, c)); progress(((n + 1) / list.length) * 0.8); await pause();
      }
    }
    const blob = await doc.write({ outputType: "blob", compression: true }); progress(1);
    return new Blob([blob], { type: "application/vnd.openxmlformats-officedocument.presentationml.presentation" });
  }

  /* ---------- 2. PNG pictures: two for each card, 1,200 dots wide ---------- */
  async function png(cards, d, title, progress) {
    const Zip = await zipLib(); await P.ready(cards, d.font);
    const zip = new Zip(), pics = await P.loadPictures(cards), g = P.page(d), zoom = 1200 / g.w, c = document.createElement("canvas"), ctx = c.getContext("2d"), digits = String(cards.length).length;
    c.width = 1200; c.height = Math.round(g.h * zoom);
    for (let i = 0; i < cards.length; i++) {
      for (const side of ["front", "back"]) {
        ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, c.width, c.height); ctx.setTransform(zoom, 0, 0, zoom, 0, 0); P.paint(ctx, P.scene(cards[i], side, d, g.w, g.h), pics);
        zip.file("card-" + String(i + 1).padStart(digits, "0") + "-" + side + ".png", await new Promise((ok, no) => c.toBlob((b) => (b ? ok(b) : no(new Error("picture"))), "image/png")));
      }
      progress(((i + 1) / cards.length) * 0.9); await pause();
    }
    const blob = await zip.generateAsync({ type: "blob" }); progress(1); return blob;
  }

  /* ---------- 3. CSV ---------- */
  // Anki reads the lines that start with #. They stop it treating < and > on a card as HTML.
  const cell = (s) => '"' + plain(s).replace(/\r?\n/g, "\n").replace(/"/g, '""') + '"';
  const csvText = (cards, d) => "#separator:Comma\r\n#html:false\r\n#columns:Front,Back\r\n" + cards.map((c) => { const s = P.sides(c, d); return cell(s.front) + "," + cell(s.back); }).join("\r\n") + "\r\n";
  const csv = async (cards, d, title, progress) => { progress(1); return new Blob([csvText(cards, d)], { type: "text/csv;charset=utf-8" }); };
  // Quizlet: a tab between the sides and a new line after each card, which are its normal import settings
  const quizlet = (cards, d) => cards.map((c) => { const s = P.sides(c, d); return make.tidy(s.front) + "\t" + make.tidy(s.back); }).join("\n");

  window.FlashExport = { pptx: pptx, png: png, csv: csv, quizlet: quizlet };
})();
