/* Images to PDF (tools/images-to-pdf.html). The visitor adds pictures, puts them in order (arrow buttons, or dragging with a mouse),
   turns the ones that are sideways, chooses a page size and margin, and saves one PDF with one picture on each page.
   Everything runs in the browser with pdf-lib. Nothing is uploaded.

   - Each picture is kept as the File the visitor chose. Only a small thumbnail is drawn at once (one at a time), and the full
     picture is read only when the PDF is made, one picture after another, so a long list does not fill the browser's memory.
   - A JPG or PNG goes into the PDF as it is (no loss of quality). Any other kind of picture (WebP, GIF, BMP ...), a JPG that the camera
     turned (EXIF orientation) and a CMYK JPG are drawn on a canvas and saved as a high-quality JPG.
   - `turn` (0, 90, 180 or 270 degrees clockwise) is applied when the picture is drawn on the page. The thumbnail is turned with CSS.
   - The order of the cards on screen is the order of the pages (the `items` list is read back from the cards).

   Registers the "images" starter in window.PdfToolStarters; js/pdf-tools.js (loaded after this file) starts it. */
(function () {
  "use strict";
  window.PdfToolStarters = window.PdfToolStarters || {};
  window.PdfToolStarters.images = start;

  var THUMB = 150;                 // longest side of a thumbnail, in CSS pixels
  var MAX_PIXELS = 16000000;       // a picture drawn on a canvas is made smaller than this (phone browsers limit canvas size)
  var PAGE_SIZES = { a4: [595.28, 841.89], letter: [612, 792] };   // width, height in points (1 point = 1/72 inch)
  var MARGINS = { none: 0, small: 28, large: 57 };                  // about 0, 10 and 20 mm
  var PX_TO_PT = 0.75;             // a picture's normal size on screen: 96 pixels to the inch
  var MAX_FIT_PT = 1440;           // the longest side of a "same size as the picture" page (PDF pages can be 14400 points at most)

  function isPicture(file) {
    return /^image\//.test(file.type) || /\.(jpe?g|png|webp|gif|bmp|avif|heic|heif|tiff?)$/i.test(file.name);
  }

  // Opens a picture file as an <img> so the browser decodes it (and applies the camera's turn, as it does on a web page).
  function openPicture(file) {
    return new Promise(function (resolve, reject) {
      var url = URL.createObjectURL(file), img = new Image();
      img.onload = function () {
        if (!img.naturalWidth || !img.naturalHeight) { URL.revokeObjectURL(url); reject(new Error("unreadable")); return; }
        resolve({ img: img, url: url });
      };
      img.onerror = function () { URL.revokeObjectURL(url); reject(new Error("unreadable")); };
      img.src = url;
    });
  }

  // ----- reading a JPG's header: the camera's turn (EXIF orientation) and the number of colour channels -----
  function exifOrientation(b, t, end) {
    var little = b[t] === 0x49;   // "II" = little-endian, "MM" = big-endian
    function u16(o) { return little ? b[o] | (b[o + 1] << 8) : (b[o] << 8) | b[o + 1]; }
    function u32(o) {
      return little ? (b[o] | (b[o + 1] << 8) | (b[o + 2] << 16) | (b[o + 3] << 24)) >>> 0
                    : ((b[o] << 24) | (b[o + 1] << 16) | (b[o + 2] << 8) | b[o + 3]) >>> 0;
    }
    if (t + 8 > end) return 1;
    var ifd = t + u32(t + 4);
    if (ifd + 2 > end) return 1;
    var count = u16(ifd);
    for (var i = 0; i < count; i++) {
      var e = ifd + 2 + i * 12;
      if (e + 12 > end) break;
      if (u16(e) === 0x0112) { var v = u16(e + 8); return v >= 1 && v <= 8 ? v : 1; }
    }
    return 1;
  }
  function jpegInfo(b) {
    var info = { orientation: 1, components: 3 };
    var p = 2;
    while (p + 4 <= b.length) {
      if (b[p] !== 0xFF) { p++; continue; }
      var m = b[p + 1];
      if (m === 0xFF) { p++; continue; }                                         // padding byte
      if (m === 0xD8 || m === 0x01 || (m >= 0xD0 && m <= 0xD7)) { p += 2; continue; }   // markers with no length
      var len = (b[p + 2] << 8) | b[p + 3];
      if (m === 0xE1 && len >= 14 && b[p + 4] === 0x45 && b[p + 5] === 0x78 && b[p + 6] === 0x69 && b[p + 7] === 0x66) {
        info.orientation = exifOrientation(b, p + 10, p + 2 + len);               // "Exif" block
      }
      if (m >= 0xC0 && m <= 0xCF && m !== 0xC4 && m !== 0xC8 && m !== 0xCC) { info.components = b[p + 9]; break; }   // frame header
      if (m === 0xDA) break;                                                      // start of the picture data
      p += 2 + len;
    }
    return info;
  }
  function kindOf(b) {
    if (b[0] === 0xFF && b[1] === 0xD8 && b[2] === 0xFF) return "jpg";
    if (b[0] === 0x89 && b[1] === 0x50 && b[2] === 0x4E && b[3] === 0x47) return "png";
    return "other";
  }

  function start(box, h) {
    var $ = function (sel) { return box.querySelector(sel); };
    var input = $("[data-input]"), pick = $("[data-pick]"), drop = $("[data-drop]");
    var editor = $("[data-editor]"), grid = $("[data-grid]"), summary = $("[data-summary]");
    var allLeft = $("[data-all-left]"), allRight = $("[data-all-right]"), sortBtn = $("[data-sort]");
    var sizeSel = $("[data-size]"), orientSel = $("[data-orient]"), marginSel = $("[data-margin]");
    var run = $("[data-run]"), clear = $("[data-clear]"), status = $("[data-status]");
    var result = $("[data-result]"), link = $("[data-download]");
    var progress = h.makeProgress(box);

    var items = [];   // { file, name, turn, card, wrap, canvas, label, drawn, shown, ... }
    var busy = false, dirty = false, downloadUrl = null, queue = [], drawing = false, generation = 0;
    var reduceMotion = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);

    function hideResult() {
      result.hidden = true;
      if (downloadUrl) { URL.revokeObjectURL(downloadUrl); downloadUrl = null; }
    }
    function changed() { dirty = true; hideResult(); refresh(); }
    // The cards are the truth for the order: read the list back from them after any move.
    function syncOrder() { items = Array.prototype.map.call(grid.children, function (li) { return li.__item; }); }

    // Updates the summary line, the buttons and the look of the cards. Each card remembers what it last showed (p.shown), so only
    // the cards that changed are touched.
    var refreshFrame = 0;
    function scheduleRefresh() {
      if (!refreshFrame) refreshFrame = requestAnimationFrame(function () { refreshFrame = 0; refresh(); });
    }
    function refresh() {
      var last = items.length - 1;
      summary.textContent = h.plural(items.length, "picture") + ", one on each page.";
      run.disabled = busy || !items.length;
      allLeft.disabled = allRight.disabled = busy || !items.length;
      sortBtn.disabled = busy || items.length < 2;
      orientSel.disabled = sizeSel.value === "fit";
      items.forEach(function (p, i) {
        var sig = i + "|" + p.turn + "|" + (i === 0) + "|" + (i === last) + "|" + busy;
        if (p.shown === sig) return;
        p.shown = sig;
        p.label.textContent = "Page " + (i + 1);
        var name = "picture " + (i + 1);
        p.left.setAttribute("aria-label", "Turn " + name + " left");
        p.right.setAttribute("aria-label", "Turn " + name + " right");
        p.earlier.setAttribute("aria-label", "Move " + name + " earlier");
        p.later.setAttribute("aria-label", "Move " + name + " later");
        p.del.setAttribute("aria-label", "Remove " + name + " (" + p.name + ")");
        p.earlier.disabled = busy || i === 0;
        p.later.disabled = busy || i === last;
        p.left.disabled = p.right.disabled = p.del.disabled = busy;
        p.wrap.style.transform = "rotate(" + p.turn + "deg)";
      });
      editor.hidden = !items.length;
      run.hidden = !items.length;
      clear.hidden = !items.length;
    }

    // ---------- thumbnails ----------
    // Drawn one after another, so many large photos do not use much memory at once.
    function pump() {
      if (drawing || !queue.length) return;
      var p = queue.shift(), gen = generation;
      drawing = true;
      openPicture(p.file).then(function (o) {
        var w = o.img.naturalWidth, hh = o.img.naturalHeight;
        if (gen !== generation) { URL.revokeObjectURL(o.url); return; }
        var fit = THUMB / Math.max(w, hh);
        var ratio = Math.min(window.devicePixelRatio || 1, 2);
        p.canvas.width = Math.max(1, Math.floor(w * fit * ratio));
        p.canvas.height = Math.max(1, Math.floor(hh * fit * ratio));
        p.canvas.style.width = Math.max(1, Math.round(w * fit)) + "px";
        p.canvas.style.height = Math.max(1, Math.round(hh * fit)) + "px";
        p.canvas.setAttribute("aria-hidden", "true");
        p.canvas.getContext("2d").drawImage(o.img, 0, 0, p.canvas.width, p.canvas.height);
        URL.revokeObjectURL(o.url);
        p.drawn = true;
        p.wrap.classList.add("is-drawn");
      }).catch(function () {
        if (gen !== generation) return;
        unreadable.push(p.name);   // a file the browser cannot show is taken out of the list
        removeItem(p, true);
      }).then(function () {
        drawing = false;
        if (!queue.length && unreadable.length) {
          status.textContent = "These files could not be read as pictures and were left out: " + unreadable.join(", ") + ".";
          unreadable = [];
        }
        pump();
      });
    }
    var unreadable = [];

    function button(text, label) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "pdf-small";
      b.textContent = text;
      b.setAttribute("aria-label", label);
      return b;
    }
    function addCard(file) {
      var li = document.createElement("li");
      li.className = "pp-card";
      var thumb = document.createElement("div");
      thumb.className = "pp-thumb";
      thumb.style.width = thumb.style.height = THUMB + "px";
      var wrap = document.createElement("div");
      wrap.className = "pp-wrap";
      var canvas = document.createElement("canvas");
      canvas.className = "pp-canvas";
      wrap.appendChild(canvas);
      thumb.appendChild(wrap);
      var label = document.createElement("p");
      label.className = "pp-label";
      var fname = document.createElement("p");
      fname.className = "pp-name";
      fname.textContent = file.name;
      fname.title = file.name;
      var actions = document.createElement("div");
      actions.className = "pp-actions";
      var p = { file: file, name: file.name, turn: 0, card: li, wrap: wrap, canvas: canvas, label: label, drawn: false };
      p.earlier = button("←", "Move picture earlier");
      p.later = button("→", "Move picture later");
      p.left = button("↶", "Turn picture left");
      p.right = button("↷", "Turn picture right");
      p.del = button("Remove", "Remove picture");
      [p.earlier, p.later, p.left, p.right].forEach(function (b) { b.className += " pp-turn"; });
      p.earlier.addEventListener("click", moveBy.bind(null, p, -1));
      p.later.addEventListener("click", moveBy.bind(null, p, 1));
      p.left.addEventListener("click", turnBy.bind(null, p, -90));
      p.right.addEventListener("click", turnBy.bind(null, p, 90));
      p.del.addEventListener("click", function () { if (!busy) removeItem(p); });
      var moves = document.createElement("div"), turns = document.createElement("div");
      moves.className = turns.className = "pp-pair";
      moves.appendChild(p.earlier); moves.appendChild(p.later);
      turns.appendChild(p.left); turns.appendChild(p.right);
      actions.appendChild(moves); actions.appendChild(turns); actions.appendChild(p.del);
      thumb.addEventListener("pointerdown", startDrag.bind(null, p));
      li.appendChild(thumb); li.appendChild(label); li.appendChild(fname); li.appendChild(actions);
      li.__item = p;
      grid.appendChild(li);
      items.push(p);
      queue.push(p);
    }
    function removeItem(p, quiet) {
      var at = queue.indexOf(p);
      if (at >= 0) queue.splice(at, 1);
      if (p.card.parentNode) p.card.parentNode.removeChild(p.card);
      p.canvas.width = p.canvas.height = 0;
      syncOrder();
      if (!quiet) changed(); else { dirty = items.length > 0; hideResult(); refresh(); }
    }
    function turnBy(p, degrees) {
      if (busy) return;
      p.turn = ((p.turn + degrees) % 360 + 360) % 360;
      changed();
    }

    // Puts `card` before `ref` (or last when ref is null). The cards that slide along to make room glide into their new places:
    // note where they were, make the move, then start each one back at its old place and let it go (the "FLIP" way).
    function placeCard(card, ref) {
      var from = items.indexOf(card.__item), to = ref ? items.indexOf(ref.__item) : items.length;
      var lo = Math.min(from, to), hi = Math.max(from, to);
      var slide = (reduceMotion || hi - lo > 80) ? [] :
        items.slice(lo, hi + 1).map(function (q) { return q.card; }).filter(function (c) { return c !== card; });
      var first = slide.map(function (c) { return c.getBoundingClientRect(); });
      grid.insertBefore(card, ref);
      syncOrder();
      slide.forEach(function (c) { c.style.transition = "none"; c.style.transform = ""; });
      var last = slide.map(function (c) { return c.getBoundingClientRect(); });
      var gliding = [];
      slide.forEach(function (c, i) {
        var dx = first[i].left - last[i].left, dy = first[i].top - last[i].top;
        if (dx || dy) { c.style.transform = "translate(" + dx + "px," + dy + "px)"; gliding.push(c); }
      });
      if (!gliding.length) return;
      void grid.offsetWidth;   // lets the browser see the starting places before they are released
      gliding.forEach(function (c) { c.style.transition = "transform 180ms ease"; c.style.transform = ""; });
      setTimeout(function () { gliding.forEach(function (c) { c.style.transition = ""; }); }, 220);
    }

    // Moves a card one place earlier or later, and keeps the focus on a move button.
    function moveBy(p, step) {
      if (busy) return;
      var other = step < 0 ? p.card.previousElementSibling : p.card.nextElementSibling;
      if (!other) return;
      placeCard(p.card, step < 0 ? other : other.nextElementSibling);
      changed();
      var first = step < 0 ? p.earlier : p.later, second = step < 0 ? p.later : p.earlier;
      (first.disabled ? second : first).focus({ preventScroll: true });
      p.card.scrollIntoView({ block: "nearest", behavior: "auto" });
    }

    // Dragging with a mouse or pen (the same way as in Organise PDF Pages). The card follows the pointer, the other cards glide out
    // of the way, and the page scrolls by itself near the top or bottom of the window. Touch screens use the arrow buttons.
    var dragging = null;
    function startDrag(p, e) {
      if (busy || e.pointerType === "touch" || (e.pointerType === "mouse" && e.button !== 0)) return;
      var r = p.card.getBoundingClientRect();
      dragging = { item: p, moved: false, x: e.clientX, y: e.clientY, px: e.clientX, py: e.clientY,
                   offX: e.clientX - r.left, offY: e.clientY - r.top, frame: 0 };
      // The listeners are on the document: moving a card in the page makes the browser let go of the pointer, so a listener on
      // the card would stop hearing from it.
      document.addEventListener("pointermove", dragMove);
      document.addEventListener("pointerup", dragEnd);
      document.addEventListener("pointercancel", dragEnd);
      e.preventDefault();
    }
    function requestDragFrame() { if (dragging && !dragging.frame) dragging.frame = requestAnimationFrame(dragFrame); }
    function dragMove(e) {
      var d = dragging;
      if (!d) return;
      d.px = e.clientX; d.py = e.clientY;
      if (!d.moved) {
        if (Math.abs(d.px - d.x) + Math.abs(d.py - d.y) < 6) return;   // still a click
        d.moved = true;
        d.item.card.classList.add("is-dragging");
        document.body.classList.add("pp-dragging");
      }
      requestDragFrame();
    }
    function dragFrame() {
      var d = dragging;
      if (!d) return;
      d.frame = 0;
      var card = d.item.card, speed = 0, edge = 90, vh = window.innerHeight;
      if (d.py < edge) speed = -Math.ceil((edge - Math.max(d.py, 0)) / edge * 22);
      else if (d.py > vh - edge) speed = Math.ceil((Math.min(d.py, vh) - (vh - edge)) / edge * 22);
      if (speed) window.scrollBy(0, speed);
      var el = document.elementFromPoint(d.px, d.py), target = el && el.closest && el.closest(".pp-card");
      if (target && target !== card && target.parentNode === grid) {
        var r = target.getBoundingClientRect();
        if (d.px < r.left + r.width / 2) { if (card.nextElementSibling !== target) placeCard(card, target); }   // left half: before it
        else if (card.previousElementSibling !== target) placeCard(card, target.nextElementSibling);             // right half: after it
        scheduleRefresh();
      }
      card.style.transform = "";   // read where its place is in the grid, then lay it over the pointer
      var home = card.getBoundingClientRect();
      card.style.transform = "translate(" + (d.px - d.offX - home.left) + "px," + (d.py - d.offY - home.top) + "px)";
      if (speed) requestDragFrame();   // keep scrolling while the pointer rests near the edge
    }
    function dragEnd() {
      var d = dragging;
      dragging = null;
      if (!d) return;
      document.removeEventListener("pointermove", dragMove);
      document.removeEventListener("pointerup", dragEnd);
      document.removeEventListener("pointercancel", dragEnd);
      if (d.frame) cancelAnimationFrame(d.frame);
      document.body.classList.remove("pp-dragging");
      if (!d.moved) return;
      var card = d.item.card;
      card.classList.remove("is-dragging");
      card.classList.add("is-dropping");
      card.style.transition = reduceMotion ? "" : "transform 160ms ease";   // glides from where it was dropped into its place
      card.style.transform = "";
      setTimeout(function () { card.style.transition = ""; card.classList.remove("is-dropping"); }, 200);
      changed();
    }

    allLeft.addEventListener("click", function () { items.forEach(function (p) { p.turn = (p.turn + 270) % 360; }); changed(); });
    allRight.addEventListener("click", function () { items.forEach(function (p) { p.turn = (p.turn + 90) % 360; }); changed(); });
    // Sorts by file name, reading the numbers in the names as numbers (IMG_2 before IMG_10).
    sortBtn.addEventListener("click", function () {
      if (busy) return;
      var sorted = items.slice().sort(function (a, b) { return a.name.localeCompare(b.name, undefined, { numeric: true, sensitivity: "base" }); });
      sorted.forEach(function (p) { grid.appendChild(p.card); });
      syncOrder();
      changed();
    });
    [sizeSel, orientSel, marginSel].forEach(function (sel) {
      sel.addEventListener("change", function () { dirty = true; hideResult(); refresh(); });
    });

    // ---------- adding pictures ----------
    function addFiles(list) {
      if (busy) return;
      var skipped = [], added = 0;
      Array.prototype.forEach.call(list, function (f) {
        if (isPicture(f)) { addCard(f); added++; } else skipped.push(f.name);
      });
      status.textContent = skipped.length ? "These files are not pictures and were left out: " + skipped.join(", ") + "." : "";
      if (added) { dirty = true; hideResult(); refresh(); pump(); }
    }
    pick.addEventListener("click", function () { input.value = ""; input.click(); });
    input.addEventListener("change", function () { if (input.files && input.files.length) addFiles(input.files); });
    drop.addEventListener("dragover", function (e) { e.preventDefault(); drop.classList.add("is-over"); });
    drop.addEventListener("dragleave", function () { drop.classList.remove("is-over"); });
    drop.addEventListener("drop", function (e) {
      e.preventDefault();
      drop.classList.remove("is-over");
      if (e.dataTransfer && e.dataTransfer.files.length) addFiles(e.dataTransfer.files);
    });
    clear.addEventListener("click", function () {
      if (busy) return;
      if (dirty) {
        window.siteConfirm({ title: "Clear the list?", message: "All the pictures will be taken out of the list.", confirmText: "Yes, clear the list" })
          .then(function (ok) { if (ok) { clearList(); } });
        return;
      }
      clearList();
    });
    function clearList() {
      generation++;
      queue = [];
      drawing = false;
      items.forEach(function (p) { p.canvas.width = p.canvas.height = 0; });
      items = [];
      grid.textContent = "";
      dirty = false;
      hideResult();
      status.textContent = "";
      refresh();
      pick.focus();
    }

    // ---------- making the PDF ----------
    async function embed(doc, file) {
      var bytes = new Uint8Array(await h.readBytes(file));
      var kind = kindOf(bytes);
      if (kind === "jpg") {
        var info = jpegInfo(bytes);
        if (info.orientation <= 1 && info.components !== 4) { try { return await doc.embedJpg(bytes); } catch (e) { /* drawn on a canvas below */ } }
      } else if (kind === "png") {
        try { return await doc.embedPng(bytes); } catch (e) { /* drawn on a canvas below */ }
      }
      return doc.embedJpg(await viaCanvas(file));
    }
    // Draws the picture on a white canvas (made smaller if it is very large) and returns it as a high-quality JPG.
    async function viaCanvas(file) {
      var o = await openPicture(file);
      var w = o.img.naturalWidth, hh = o.img.naturalHeight;
      var scale = Math.min(1, Math.sqrt(MAX_PIXELS / (w * hh)));
      var c = document.createElement("canvas");
      c.width = Math.max(1, Math.round(w * scale));
      c.height = Math.max(1, Math.round(hh * scale));
      var ctx = c.getContext("2d");
      ctx.fillStyle = "#ffffff";
      ctx.fillRect(0, 0, c.width, c.height);
      ctx.drawImage(o.img, 0, 0, c.width, c.height);
      URL.revokeObjectURL(o.url);
      var blob = await new Promise(function (resolve) { c.toBlob(resolve, "image/jpeg", 0.92); });
      c.width = c.height = 0;
      if (!blob) throw new Error("unreadable");
      return new Uint8Array(await h.readBytes(blob));
    }

    // Adds one page and draws the picture on it, turned clockwise by `turn` degrees and centred inside the margin.
    function addPage(doc, image, turn, size, orient, margin) {
      var sideways = turn === 90 || turn === 270;
      var iw = sideways ? image.height : image.width, ih = sideways ? image.width : image.height;   // as it looks after turning
      var pw, ph, scale;
      if (size === "fit") {
        // The page is the picture's size on screen (96 pixels to the inch), kept below MAX_FIT_PT, plus the margin.
        scale = Math.min(PX_TO_PT, MAX_FIT_PT / Math.max(iw, ih));
        pw = iw * scale + 2 * margin;
        ph = ih * scale + 2 * margin;
      } else {
        var dims = PAGE_SIZES[size];
        var landscape = orient === "landscape" || (orient === "auto" && iw > ih);
        pw = landscape ? dims[1] : dims[0];
        ph = landscape ? dims[0] : dims[1];
        // Fits inside the margin, but is never made larger than its normal size on screen (a small picture is not stretched).
        scale = Math.min((pw - 2 * margin) / iw, (ph - 2 * margin) / ih, PX_TO_PT);
      }
      var page = doc.addPage([pw, ph]);
      var W = image.width * scale, H = image.height * scale;           // the picture before turning
      var phi = -turn * Math.PI / 180;                                 // pdf-lib turns anticlockwise, so a clockwise turn is negative
      var a = W / 2, b = H / 2;
      // pdf-lib turns the picture about its bottom-left corner: choose that corner so the picture's centre ends on the page's centre.
      var x = pw / 2 - (a * Math.cos(phi) - b * Math.sin(phi));
      var y = ph / 2 - (a * Math.sin(phi) + b * Math.cos(phi));
      page.drawImage(image, { x: x, y: y, width: W, height: H, rotate: PDFLib.degrees((360 - turn) % 360) });
    }

    async function save() {
      if (busy || !items.length) return;
      busy = true;
      hideResult();
      refresh();
      status.textContent = "Making your PDF…";
      var started = Date.now(), n = items.length, current = "";
      progress.show("img", "Preparing the pictures…");
      try {
        var doc = await PDFLib.PDFDocument.create();
        var size = sizeSel.value, orient = orientSel.value, margin = MARGINS[marginSel.value] || 0;
        for (var i = 0; i < n; i++) {
          var p = items[i];
          current = p.name;
          progress.set(0.9 * i / n, "Adding picture " + (i + 1) + " of " + n + "…");
          await h.wait(0);   // lets the bar be drawn between pictures
          addPage(doc, await embed(doc, p.file), p.turn, size, orient, margin);
        }
        current = "";
        progress.set(0.92, "Writing the file…");
        var bytes = await doc.save();
        await progress.finish(started);
        progress.hide();
        downloadUrl = URL.createObjectURL(new Blob([bytes], { type: "application/pdf" }));
        var name = n === 1 ? items[0].name.replace(/\.[^.]*$/, "") + ".pdf" : "pictures.pdf";
        link.href = downloadUrl;
        link.download = name;
        link.textContent = "Download " + name;
        result.hidden = false;
        dirty = false;
        status.textContent = "Your PDF is ready: " + h.plural(n, "page") + ", " + h.formatSize(bytes.length) + ".";
        // With many pictures the visitor may be a long way down: bring the download button into view and give it the focus.
        result.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "center" });
        link.focus({ preventScroll: true });
      } catch (err) {
        progress.hide();
        status.textContent = "The PDF could not be made" + (current ? ": " + current + " could not be added" : "") + "." +
          (err && err.message && err.message !== "unreadable" ? " (" + err.message + ")" : "");
      }
      busy = false;
      refresh();
    }
    run.addEventListener("click", save);

    window.addEventListener("beforeunload", function (e) {
      if (dirty && items.length) { e.preventDefault(); e.returnValue = ""; }
    });
    refresh();
  }
})();
