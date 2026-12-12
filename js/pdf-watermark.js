/* Add Watermark (tools/add-watermark.html). The visitor chooses a PDF, then the words, how many watermarks, the direction, the text size,
   the colour, how strong it looks and which pages. A preview of one page shows the watermark in place. Add watermark writes the words
   onto the pages and gives a new PDF to download. Everything runs in the browser. Nothing is uploaded.

   - One function (layout) works out where the watermarks go, in points on the page as the visitor sees it. The preview and the saved file
     both use it, so they match. A page that is turned (/Rotate 90, 180 or 270) is shown turned, so each position is changed back into the
     page's own coordinates and the text is turned to match (same method as js/pdf-numbers.js).
   - pdf-lib writes the words (Helvetica Bold, with opacity). PDF.js (js/vendor/pdfjs-6.5.438/) draws the preview page.
   - The text size is chosen from the page: the words fill a share of the line they run along, so a long word is smaller than a short one.

   Registers the "watermark" starter in window.PdfToolStarters; js/pdf-tools.js (loaded after this file) starts it. */
(function () {
  "use strict";
  var me = document.currentScript;
  var PDFJS = new URL("vendor/pdfjs-6.5.438/", me ? me.src : location.href).href;   // folder of the PDF.js files
  var PREVIEW_WIDTH = 260;   // width of the preview page, in CSS pixels
  var LIFT = 0.35;           // the baseline sits this many text sizes below the middle of the capital letters
  var SHARE = { one: { small: 0.4, medium: 0.6, large: 0.8 }, tile: { small: 0.2, medium: 0.3, large: 0.45 } };   // share of the page line
  var COLOURS = { grey: [128, 128, 128], red: [200, 30, 30], blue: [30, 80, 200], green: [20, 130, 60], black: [0, 0, 0] };

  window.PdfToolStarters = window.PdfToolStarters || {};
  window.PdfToolStarters.watermark = start;

  var pdfjsPromise = null;
  function loadPdfJs() {
    if (!pdfjsPromise) {
      pdfjsPromise = import(PDFJS + "pdf.min.mjs").then(function (lib) {
        lib.GlobalWorkerOptions.workerSrc = PDFJS + "pdf.worker.min.mjs";
        return lib;
      });
      pdfjsPromise.catch(function () { pdfjsPromise = null; });   // allow another try after a network problem
    }
    return pdfjsPromise;
  }

  // Where the watermarks go on a page that is vw by vh points as shown. `tw` is the width of the words and `size` the text size.
  // Returns the middle point of each watermark (origin at the bottom left of the page, y going up).
  function layout(vw, vh, tw, size, deg, mode) {
    if (mode !== "tile") return [{ x: vw / 2, y: vh / 2 }];
    var t = deg * Math.PI / 180, c = Math.cos(t), s = Math.sin(t);
    var stepA = tw * 1.35, stepB = size * 4;   // along the words, and from one line to the next
    var reach = Math.hypot(vw, vh) / 2 + tw;
    var hx = Math.abs(tw / 2 * c) + Math.abs(size / 2 * s), hy = Math.abs(tw / 2 * s) + Math.abs(size / 2 * c);
    var out = [];
    for (var j = -Math.ceil(reach / stepB); j <= Math.ceil(reach / stepB); j++) {
      for (var i = -Math.ceil(reach / stepA); i <= Math.ceil(reach / stepA); i++) {
        var a = i * stepA + (j % 2 ? stepA / 2 : 0), b = j * stepB;   // every second line is moved half a step along
        var x = vw / 2 + a * c - b * s, y = vh / 2 + a * s + b * c;
        if (x + hx > 0 && x - hx < vw && y + hy > 0 && y - hy < vh) out.push({ x: x, y: y });
      }
    }
    return out;
  }

  // The text size (points) for a page as shown: the words fill a share of the longest straight line through the middle in that direction.
  function sizeFor(vw, vh, deg, mode, sizeKey, unit) {
    var c = Math.abs(Math.cos(deg * Math.PI / 180)), s = Math.abs(Math.sin(deg * Math.PI / 180));
    var span = Math.min(c > 1e-6 ? vw / c : Infinity, s > 1e-6 ? vh / s : Infinity);
    return Math.max(6, Math.min(400, span * SHARE[mode][sizeKey] / unit));   // unit = width of the words at size 1
  }

  function start(box, h) {
    var $ = function (sel) { return box.querySelector(sel); };
    var input = $("[data-input]"), pick = $("[data-pick]"), drop = $("[data-drop]");
    var editor = $("[data-editor]"), summary = $("[data-summary]");
    var textInput = $("[data-text]"), layoutSel = $("[data-layout]"), angleSel = $("[data-angle]"), sizeSel = $("[data-size]");
    var kindSel = $("[data-wmkind]"), wordsBox = $("[data-words-box]"), pictureBox = $("[data-picture-box]"), colourBox = $("[data-colour-box]");
    var picPick = $("[data-picpick]"), picInput = $("[data-picinput]"), picNote = $("[data-picnote]");
    var colourSel = $("[data-colour]"), strengthSel = $("[data-strength]"), pagesSel = $("[data-pages]");
    var rangesBox = $("[data-ranges-box]"), rangesInput = $("[data-ranges]");
    var canvas = $("[data-canvas]"), over = $("[data-over]"), previewNote = $("[data-preview-note]");
    var run = $("[data-run]"), clear = $("[data-clear]"), status = $("[data-status]");
    var result = $("[data-result]"), link = $("[data-download]");
    var progress = h.makeProgress(box);

    var fileName = "", pdfBytes = null, pdfDoc = null, pageCount = 0;
    var busy = false, downloadUrl = null, previewToken = 0, previewDims = null, previewTimer = 0;
    var pic = null;   // the chosen picture: { img (for the preview), bytes (PNG for the file), aspect (width / height), name }
    var measure = null, allowed = null;   // a Helvetica Bold font used only to measure the words, and the characters it can write
    var reduceMotion = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);

    function hideResult() {
      result.hidden = true;
      if (downloadUrl) { URL.revokeObjectURL(downloadUrl); downloadUrl = null; }
    }

    // The settings as they are now, with a problem message when the file cannot be marked yet ("problem" is empty when all is well).
    function settings() {
      var text = textInput.value.replace(/\s+/g, " ").trim();
      var s = { kind: kindSel.value, text: text, mode: layoutSel.value, angle: Number(angleSel.value), sizeKey: sizeSel.value, colour: COLOURS[colourSel.value] || COLOURS.grey,
                opacity: Number(strengthSel.value), pages: [], problem: "" };
      if (s.kind === "picture") {
        if (!pic) { s.problem = "Choose a picture for the watermark."; return s; }
      } else if (!text) { s.problem = "Type the words for the watermark."; return s; }
      if (s.kind === "text" && allowed) {
        for (var i = 0; i < text.length; i++) {
          if (!allowed[text.charCodeAt(i)]) { s.problem = "The letter “" + text.charAt(i) + "” cannot be used. Use English letters, numbers and common signs."; return s; }
        }
      }
      if (pagesSel.value === "some") {
        var parsed = h.parseRanges(rangesInput.value, pageCount);
        if (parsed.error) { s.problem = parsed.error; return s; }
        var seen = {};
        parsed.ranges.forEach(function (r) { for (var p = r[0]; p <= r[1]; p++) if (!seen[p]) { seen[p] = true; s.pages.push(p); } });
        s.pages.sort(function (a, b) { return a - b; });
      } else {
        for (var n = 1; n <= pageCount; n++) s.pages.push(n);
      }
      return s;
    }

    function refresh() {
      var s = settings();
      summary.textContent = h.plural(pageCount, "page") + ". " + (s.problem ? s.problem : "The watermark goes on " + h.plural(s.pages.length, "page") + ".");
      run.disabled = busy || !pdfDoc || !!s.problem;
      drawOverlay(s);
      return s;
    }

    // ---------- the preview ----------
    // Draws the watermark over the preview page, in the same places and size that Add watermark uses. previewDims is the shown page's size in points.
    function drawOverlay(s) {
      var ctx = over.getContext("2d");
      ctx.clearRect(0, 0, over.width, over.height);
      if (!previewDims || s.problem || !measure || s.pages.indexOf(previewDims.number) < 0) return;
      var k = over.width / previewDims.width;   // canvas pixels per point
      var picture = s.kind === "picture";
      var tw1 = picture ? pic.aspect : measure.widthOfTextAtSize(s.text, 1);   // width at size 1 (a picture's size is its height)
      var size = sizeFor(previewDims.width, previewDims.height, s.angle, s.mode, s.sizeKey, tw1);
      var spots = layout(previewDims.width, previewDims.height, tw1 * size, size, s.angle, s.mode);
      var lift = picture ? 0.5 : LIFT;
      ctx.fillStyle = "rgb(" + s.colour.join(",") + ")";
      ctx.globalAlpha = s.opacity;
      ctx.font = "bold " + (size * k) + "px Helvetica, Arial, sans-serif";
      ctx.textAlign = "center";
      ctx.textBaseline = "alphabetic";
      spots.forEach(function (p) {
        ctx.save();
        ctx.translate(p.x * k, (previewDims.height - p.y) * k);
        ctx.rotate(-s.angle * Math.PI / 180);
        if (picture) ctx.drawImage(pic.img, -tw1 * size * k / 2, -size * k / 2, tw1 * size * k, size * k);
        else ctx.fillText(s.text, 0, lift * size * k);
        ctx.restore();
      });
      ctx.globalAlpha = 1;
    }
    // Draws the first page that gets a watermark (a short wait while the visitor is typing the page numbers).
    function schedulePreview() {
      clearTimeout(previewTimer);
      previewTimer = setTimeout(renderPreview, 250);
    }
    function renderPreview() {
      if (!pdfDoc) return;
      var s = settings();
      var shownPage = s.pages.length ? s.pages[0] : (previewDims ? previewDims.number : 1);
      if (previewDims && previewDims.number === shownPage) return;
      var token = ++previewToken;
      previewNote.textContent = "Preview of page " + shownPage;
      pdfDoc.getPage(shownPage).then(function (page) {
        if (token !== previewToken) return;
        var base = page.getViewport({ scale: 1 });   // the page as it is shown, so a turned page is turned here too
        var ratio = Math.min(window.devicePixelRatio || 1, 2);
        var vp = page.getViewport({ scale: PREVIEW_WIDTH / base.width * ratio });
        canvas.width = over.width = Math.floor(vp.width);
        canvas.height = over.height = Math.floor(vp.height);
        canvas.style.width = over.style.width = PREVIEW_WIDTH + "px";
        canvas.style.height = over.style.height = Math.round(base.height * PREVIEW_WIDTH / base.width) + "px";
        return page.render({ canvas: canvas, canvasContext: canvas.getContext("2d"), viewport: vp }).promise.then(function () {
          if (token !== previewToken) return;
          previewDims = { width: base.width, height: base.height, number: shownPage };
          page.cleanup();
          drawOverlay(settings());
        });
      }).catch(function () {
        if (token === previewToken) { previewDims = null; previewNote.textContent = "The preview could not be drawn, but the watermark can still be added."; }
      });
    }

    function changed(newPage) {
      hideResult();
      status.textContent = "";
      refresh();
      if (newPage) schedulePreview();
    }
    [textInput, rangesInput].forEach(function (el) { el.addEventListener("input", function () { changed(el === rangesInput); }); });
    [layoutSel, angleSel, sizeSel, colourSel, strengthSel].forEach(function (el) { el.addEventListener("change", function () { changed(false); }); });
    pagesSel.addEventListener("change", function () {
      rangesBox.hidden = pagesSel.value !== "some";
      if (!rangesBox.hidden) rangesInput.focus();
      changed(true);
    });
    // Words or a picture: only the matching settings are shown (the colour belongs to words only).
    kindSel.addEventListener("change", function () {
      var picture = kindSel.value === "picture";
      wordsBox.hidden = picture;
      colourBox.hidden = picture;
      pictureBox.hidden = !picture;
      changed(false);
    });
    // A chosen picture is drawn on a canvas (at most 1600 pixels along its longer side) and kept as a PNG, so any picture type the browser
    // can show works, a see-through background is kept, and a turned phone photo comes out the right way up.
    picPick.addEventListener("click", function () { picInput.value = ""; picInput.click(); });
    picInput.addEventListener("change", function () {
      var file = picInput.files && picInput.files[0];
      if (!file) return;
      var url = URL.createObjectURL(file), img = new Image();
      img.onload = function () {
        var scale = Math.min(1, 1600 / Math.max(img.naturalWidth, img.naturalHeight));
        var c = document.createElement("canvas");
        c.width = Math.max(1, Math.round(img.naturalWidth * scale));
        c.height = Math.max(1, Math.round(img.naturalHeight * scale));
        c.getContext("2d").drawImage(img, 0, 0, c.width, c.height);
        c.toBlob(function (blob) {
          URL.revokeObjectURL(url);
          if (!blob) { picNote.textContent = file.name + " could not be used. Try another picture."; return; }
          blob.arrayBuffer().then(function (buf) {
            pic = { img: c, bytes: new Uint8Array(buf), aspect: c.width / c.height, name: file.name };
            picNote.textContent = "Picture: " + file.name;
            changed(false);
          });
        }, "image/png");
      };
      img.onerror = function () { URL.revokeObjectURL(url); picNote.textContent = file.name + " could not be read as a picture. Try a JPG or PNG file."; };
      img.src = url;
    });
    Array.prototype.forEach.call(box.querySelectorAll("[data-chip]"), function (b) {
      b.addEventListener("click", function () { textInput.value = b.getAttribute("data-chip"); changed(false); });
    });

    // ---------- saving ----------
    // Changes a point on the page as shown (origin bottom left) into the page's own coordinates.
    function toPage(page, vx, vy) {
      var angle = ((page.getRotation().angle % 360) + 360) % 360;
      var cb = page.getCropBox(), W = cb.width, H = cb.height;
      var ux, uy;
      if (angle === 90) { ux = W - vy; uy = vx; }
      else if (angle === 180) { ux = W - vx; uy = H - vy; }
      else if (angle === 270) { ux = vy; uy = H - vx; }
      else { ux = vx; uy = vy; }
      return { x: cb.x + ux, y: cb.y + uy, turn: angle };
    }

    async function save() {
      if (busy || !pdfBytes) return;
      var s = refresh();
      if (s.problem) { status.textContent = s.problem; return; }
      busy = true;
      hideResult();
      refresh();
      status.textContent = "Adding the watermark…";
      var started = Date.now();
      progress.show("load", "Adding the watermark…");
      try {
        var doc = await PDFLib.PDFDocument.load(pdfBytes);
        var picture = s.kind === "picture";
        var font = picture ? null : await doc.embedFont(PDFLib.StandardFonts.HelveticaBold);
        var emb = picture ? await doc.embedPng(pic.bytes) : null;
        var lift = picture ? 0.5 : LIFT;
        var pages = doc.getPages();
        var tw1 = picture ? pic.aspect : font.widthOfTextAtSize(s.text, 1);
        var t = s.angle * Math.PI / 180;
        for (var n = 0; n < s.pages.length; n++) {
          var page = pages[s.pages[n] - 1];
          var turn = ((page.getRotation().angle % 360) + 360) % 360;
          var cb = page.getCropBox();
          var vw = turn === 90 || turn === 270 ? cb.height : cb.width, vh = turn === 90 || turn === 270 ? cb.width : cb.height;
          var size = sizeFor(vw, vh, s.angle, s.mode, s.sizeKey, tw1), tw = tw1 * size;
          layout(vw, vh, tw, size, s.angle, s.mode).forEach(function (p) {
            // where the words start, so that the middle of them lands on the middle point
            var sx = p.x - tw / 2 * Math.cos(t) + lift * size * Math.sin(t);
            var sy = p.y - tw / 2 * Math.sin(t) - lift * size * Math.cos(t);
            var at = toPage(page, sx, sy);
            if (picture) {
              page.drawImage(emb, { x: at.x, y: at.y, width: tw, height: size, opacity: s.opacity, rotate: PDFLib.degrees(s.angle + at.turn) });
              return;
            }
            page.drawText(s.text, { x: at.x, y: at.y, size: size, font: font, color: PDFLib.rgb(s.colour[0] / 255, s.colour[1] / 255, s.colour[2] / 255),
                                    opacity: s.opacity, rotate: PDFLib.degrees(s.angle + at.turn) });
          });
          if (n % 25 === 0) { progress.set(0.8 * n / s.pages.length); await h.wait(0); }   // lets the bar be drawn
        }
        progress.set(0.85, "Writing the new file…");
        var bytes = await doc.save();
        await progress.finish(started);
        progress.hide();
        downloadUrl = URL.createObjectURL(new Blob([bytes], { type: "application/pdf" }));
        var name = fileName.replace(/\.pdf$/i, "") + "-watermarked.pdf";
        link.href = downloadUrl;
        link.download = name;
        link.textContent = "Download " + name;
        result.hidden = false;
        status.textContent = "Your PDF is ready: " + h.plural(pages.length, "page") + ", " + h.formatSize(bytes.length) + ".";
        result.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "center" });
        link.focus({ preventScroll: true });
      } catch (err) {
        progress.hide();
        status.textContent = "The watermark could not be added." + (err && err.message ? " (" + err.message + ")" : "");
      }
      busy = false;
      refresh();
    }
    run.addEventListener("click", save);

    // ---------- opening a file ----------
    function reset() {
      previewToken++;
      clearTimeout(previewTimer);
      if (pdfDoc) pdfDoc.loadingTask.destroy();   // PDF.js 6: the document is closed through its loading task
      pdfDoc = null; pdfBytes = null; pageCount = 0; previewDims = null;
      canvas.width = canvas.height = over.width = over.height = 0;
      editor.hidden = true;
      run.hidden = true;
      clear.hidden = true;
      drop.hidden = false;
      hideResult();
    }
    // A font to measure the words with, and a lookup of the characters Helvetica Bold can write (by character code).
    function prepareFont() {
      if (measure) return Promise.resolve();
      return PDFLib.PDFDocument.create().then(function (d) { return d.embedFont(PDFLib.StandardFonts.HelveticaBold); }).then(function (f) {
        measure = f;
        allowed = {};
        f.getCharacterSet().forEach(function (code) { allowed[code] = true; });
      });
    }
    function loadFile(file) {
      if (busy) return;
      if (!h.isPdf(file)) { status.textContent = file.name + " is not a PDF file."; return; }
      reset();
      busy = true;
      status.textContent = "Opening " + file.name + "…";
      var started = Date.now();
      progress.show("load", "Loading into your browser…");
      h.readBytes(file, function (loaded) { progress.set(0.7 * loaded / (file.size || 1)); }).then(function (buf) {
        pdfBytes = new Uint8Array(buf);
        return PDFLib.PDFDocument.load(pdfBytes);   // checks now that the file can be saved later (not protected)
      }).then(function () {
        return prepareFont();
      }).then(function () {
        progress.set(0.8, "Preparing the preview…");
        return loadPdfJs();
      }).then(function (lib) {
        return lib.getDocument({ data: pdfBytes.slice(), cMapUrl: PDFJS + "cmaps/", cMapPacked: true, standardFontDataUrl: PDFJS + "standard_fonts/",
                                 wasmUrl: PDFJS + "wasm/", iccUrl: PDFJS + "iccs/", isEvalSupported: false, enableXfa: false }).promise;
      }).then(function (doc) {
        pdfDoc = doc;
        pageCount = doc.numPages;
        fileName = file.name;
        return progress.finish(started);
      }).then(function () {
        progress.hide();
        busy = false;
        drop.hidden = true;
        editor.hidden = false;
        run.hidden = false;
        clear.hidden = false;
        pagesSel.value = "all";
        rangesBox.hidden = true;
        rangesInput.value = "";
        status.textContent = "";
        refresh();
        renderPreview();
      }).catch(function (err) {
        progress.hide();
        busy = false;
        var text = String((err && err.name) || "") + " " + String((err && err.message) || "");
        var reason = " could not be opened as a PDF.";
        if (/encrypt|password/i.test(text)) reason = " is protected with a password, so it cannot be changed.";
        else if (/import|module|fetch|network/i.test(text)) reason = ": the page viewer could not be loaded. Check your connection and try again.";
        reset();
        status.textContent = file.name + reason;
      });
    }
    pick.addEventListener("click", function () { input.value = ""; input.click(); });
    input.addEventListener("change", function () { if (input.files && input.files[0]) loadFile(input.files[0]); });
    drop.addEventListener("dragover", function (e) { e.preventDefault(); drop.classList.add("is-over"); });
    drop.addEventListener("dragleave", function () { drop.classList.remove("is-over"); });
    drop.addEventListener("drop", function (e) {
      e.preventDefault();
      drop.classList.remove("is-over");
      if (e.dataTransfer && e.dataTransfer.files.length) loadFile(e.dataTransfer.files[0]);
    });
    clear.addEventListener("click", function () {
      if (busy) return;
      reset();
      status.textContent = "";
      pick.focus();
    });
    // Start PDF.js loading in the background once the page is idle, so opening the first file is quicker.
    setTimeout(function () { loadPdfJs().catch(function () { /* tried again when a file is chosen */ }); }, 1500);
  }
})();
