/* Add Header and Footer (tools/header-footer.html). The visitor chooses a PDF, then types text for the left, middle and right of the
   top (header) and bottom (footer) of the pages. {page} stands for the page number and {pages} for the last number. A preview of one
   page shows the text in place. Save PDF writes the text onto the pages and gives a new PDF to download. Everything runs in the
   browser. Nothing is uploaded.

   - pdf-lib writes the text (Helvetica, black). A page that is turned (/Rotate 90, 180 or 270) is shown turned, so the position is
     worked out as the visitor sees the page and then changed back into the page's own coordinates (same method as js/pdf-numbers.js).
   - PDF.js (js/vendor/pdfjs-6.5.438/) draws the preview page. It is loaded only when a file is chosen.
   - Only characters Helvetica can write are accepted; anything else stops the save and says which letter.

   Registers the "headfoot" starter in window.PdfToolStarters; js/pdf-tools.js (loaded after this file) starts it. */
(function () {
  "use strict";
  var me = document.currentScript;
  var PDFJS = new URL("vendor/pdfjs-6.5.438/", me ? me.src : location.href).href;   // folder of the PDF.js files
  var PREVIEW_WIDTH = 260;   // width of the preview page, in CSS pixels
  var MARGIN = 30;           // distance from the page edge, in points (about 10 mm)
  var SIZES = { small: 9, medium: 11, large: 14 };   // text size in points

  window.PdfToolStarters = window.PdfToolStarters || {};
  window.PdfToolStarters.headfoot = start;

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

  var KEYS = ["hl", "hc", "hr", "fl", "fc", "fr"];   // header left, middle, right; footer left, middle, right
  var POSITION = { hl: "top-left", hc: "top-center", hr: "top-right", fl: "bottom-left", fc: "bottom-center", fr: "bottom-right" };

  // The text for one page: {page} becomes the number and {pages} the last number.
  function expand(text, n, last) {
    return text.replace(/\{page\}/gi, String(n)).replace(/\{pages\}/gi, String(last));
  }

  function start(box, h) {
    var $ = function (sel) { return box.querySelector(sel); };
    var input = $("[data-input]"), pick = $("[data-pick]"), drop = $("[data-drop]");
    var editor = $("[data-editor]"), summary = $("[data-summary]");
    var sizeSel = $("[data-size]"), fields = {};
    KEYS.forEach(function (k) { fields[k] = $('[data-hf="' + k + '"]'); });
    var firstInput = $("[data-first]"), startInput = $("[data-startpage]");
    var sheet = $("[data-sheet]"), canvas = $("[data-canvas]"), marks = {}, previewNote = $("[data-preview-note]");
    var run = $("[data-run]"), clear = $("[data-clear]"), status = $("[data-status]");
    var result = $("[data-result]"), link = $("[data-download]");
    var progress = h.makeProgress(box);
    KEYS.forEach(function (k) {   // one small mark on the preview page for each of the six places
      var el = document.createElement("span");
      el.className = "pn-mark";
      el.setAttribute("aria-hidden", "true");
      el.hidden = true;
      sheet.appendChild(el);
      marks[k] = el;
    });

    var fileName = "", pdfBytes = null, pdfDoc = null, pageCount = 0;
    var busy = false, downloadUrl = null, previewToken = 0, previewDims = null, previewTimer = 0;
    var allowed = null;   // the characters Helvetica can write (by character code)
    var reduceMotion = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);

    function hideResult() {
      result.hidden = true;
      if (downloadUrl) { URL.revokeObjectURL(downloadUrl); downloadUrl = null; }
    }

    // The settings, with numbers kept inside what makes sense (the boxes are left as typed until the visitor leaves them).
    // "problem" says why the file cannot be saved yet (empty when all is well).
    function settings() {
      var first = parseInt(firstInput.value, 10);
      if (!isFinite(first) || first < 0) first = 1;
      var from = parseInt(startInput.value, 10);
      if (!isFinite(from) || from < 1) from = 1;
      if (from > pageCount) from = pageCount;
      var s = { text: {}, size: SIZES[sizeSel.value] || 11, first: first, from: from, problem: "", any: false };
      KEYS.forEach(function (k) {
        var t = fields[k].value.replace(/\s+/g, " ").trim();
        s.text[k] = t;
        if (t) s.any = true;
        if (allowed && !s.problem) {
          for (var i = 0; i < t.length; i++) {
            if (!allowed[t.charCodeAt(i)]) { s.problem = "The letter \u201c" + t.charAt(i) + "\u201d cannot be used. Use English letters, numbers and common signs."; break; }
          }
        }
      });
      if (!s.any && !s.problem) s.problem = "Type some text for the header or footer.";
      return s;
    }

    function refresh() {
      var s = settings();
      var count = pageCount - s.from + 1;
      var last = s.first + count - 1;
      summary.textContent = h.plural(pageCount, "page") + ". The text goes on " + h.plural(count, "page") + " (page " + s.from +
        (count > 1 ? " to " + pageCount : "") + "), numbered from " + s.first + " to " + last + ".";
      if (s.problem && !busy) status.textContent = s.problem;
      else if (!busy && /cannot be used|Type some text/.test(status.textContent)) status.textContent = "";
      run.disabled = busy || !pdfDoc || !!s.problem;
      drawMark(s);
    }

    // ---------- the preview ----------
    // Puts the text on the preview page in the six places. previewDims is the shown page's size in points.
    function drawMark(s) {
      var k = previewDims ? canvas.clientWidth / previewDims.width : 0;   // CSS pixels per point
      var last = s.first + (pageCount - s.from);
      KEYS.forEach(function (key) {
        var mark = marks[key], text = s.text[key];
        if (!previewDims || !text) { mark.hidden = true; return; }
        var position = POSITION[key];
        mark.hidden = false;
        mark.textContent = expand(text, s.first, last);
        mark.style.fontSize = (s.size * k) + "px";
        var edge = (MARGIN * k) + "px";
        var top = /^top/.test(position), side = position.replace(/^(top|bottom)-?/, "");
        mark.style.top = top ? "calc(" + edge + " - " + (0.2 * s.size * k) + "px)" : "auto";
        mark.style.bottom = top ? "auto" : "calc(" + edge + " - " + (0.2 * s.size * k) + "px)";
        mark.style.left = side === "left" ? edge : side === "right" ? "auto" : "50%";
        mark.style.right = side === "right" ? edge : "auto";
        mark.style.transform = side === "center" ? "translateX(-50%)" : "none";
      });
    }
    // Draws the page the numbers start on (once per change of that page; a short wait while the visitor is typing).
    function schedulePreview() {
      clearTimeout(previewTimer);
      previewTimer = setTimeout(renderPreview, 250);
    }
    function renderPreview() {
      if (!pdfDoc) return;
      var s = settings(), token = ++previewToken, shownPage = s.from;
      if (previewDims && previewDims.number === shownPage) return;
      previewNote.textContent = "Preview of page " + shownPage + ", where the text starts";
      pdfDoc.getPage(shownPage).then(function (page) {
        if (token !== previewToken) return;
        var base = page.getViewport({ scale: 1 });   // the page as it is shown, so a turned page is turned here too
        var ratio = Math.min(window.devicePixelRatio || 1, 2);
        var vp = page.getViewport({ scale: PREVIEW_WIDTH / base.width * ratio });
        canvas.width = Math.floor(vp.width);
        canvas.height = Math.floor(vp.height);
        canvas.style.width = PREVIEW_WIDTH + "px";
        canvas.style.height = Math.round(base.height * PREVIEW_WIDTH / base.width) + "px";
        return page.render({ canvas: canvas, canvasContext: canvas.getContext("2d"), viewport: vp }).promise.then(function () {
          if (token !== previewToken) return;
          previewDims = { width: base.width, height: base.height, number: shownPage };
          page.cleanup();
          drawMark(settings());
        });
      }).catch(function () {
        if (token === previewToken) { previewDims = null; drawMark(settings()); previewNote.textContent = "The preview could not be drawn, but the text can still be added."; }
      });
    }

    function changed(newPage) {
      hideResult();
      status.textContent = "";
      refresh();
      if (newPage) { previewDims = null; schedulePreview(); }
    }
    sizeSel.addEventListener("change", function () { changed(false); });
    KEYS.forEach(function (k) { fields[k].addEventListener("input", function () { changed(false); }); });
    firstInput.addEventListener("input", function () { changed(false); });
    startInput.addEventListener("input", function () { changed(true); });
    // When the visitor leaves a number box, show what is really used (a empty or out-of-range box is put right).
    firstInput.addEventListener("change", function () { firstInput.value = settings().first; changed(false); });
    startInput.addEventListener("change", function () { startInput.value = settings().from; changed(true); });

    // ---------- saving ----------
    // Works out where the text starts, as the visitor sees the page, then turns that into the page's own coordinates.
    function place(page, text, font, s, position) {
      var angle = ((page.getRotation().angle % 360) + 360) % 360;
      var cb = page.getCropBox();
      var W = cb.width, H = cb.height;                        // the page's own width and height
      var vw = angle === 90 || angle === 270 ? H : W;          // as shown
      var vh = angle === 90 || angle === 270 ? W : H;
      var tw = font.widthOfTextAtSize(text, s.size);
      var top = /^top/.test(position), side = position.replace(/^(top|bottom)-?/, "");
      var vx = side === "left" ? MARGIN : side === "right" ? vw - MARGIN - tw : (vw - tw) / 2;
      var vy = top ? vh - MARGIN - s.size * 0.75 : MARGIN;   // the line the text stands on
      var ux, uy;
      if (angle === 90) { ux = W - vy; uy = vx; }
      else if (angle === 180) { ux = W - vx; uy = H - vy; }
      else if (angle === 270) { ux = vy; uy = H - vx; }
      else { ux = vx; uy = vy; }
      return { x: cb.x + ux, y: cb.y + uy, rotate: PDFLib.degrees(angle) };
    }

    async function save() {
      if (busy || !pdfBytes || settings().problem) return;
      busy = true;
      hideResult();
      refresh();
      status.textContent = "Adding the text…";
      var started = Date.now();
      progress.show("load", "Adding the text…");
      try {
        var s = settings();
        var doc = await PDFLib.PDFDocument.load(pdfBytes);
        var font = await doc.embedFont(PDFLib.StandardFonts.Helvetica);
        var pages = doc.getPages();
        var last = s.first + (pages.length - s.from);
        for (var i = s.from - 1; i < pages.length; i++) {
          KEYS.forEach(function (key) {
            if (!s.text[key]) return;
            var text = expand(s.text[key], s.first + i - (s.from - 1), last);
            var at = place(pages[i], text, font, s, POSITION[key]);
            pages[i].drawText(text, { x: at.x, y: at.y, size: s.size, font: font, color: PDFLib.rgb(0, 0, 0), rotate: at.rotate });
          });
          if (i % 25 === 0) { progress.set(0.8 * (i - s.from + 1) / (pages.length - s.from + 1)); await h.wait(0); }   // lets the bar be drawn
        }
        progress.set(0.85, "Writing the new file…");
        var bytes = await doc.save();
        await progress.finish(started);
        progress.hide();
        downloadUrl = URL.createObjectURL(new Blob([bytes], { type: "application/pdf" }));
        var name = fileName.replace(/\.pdf$/i, "") + "-header-footer.pdf";
        link.href = downloadUrl;
        link.download = name;
        link.textContent = "Download " + name;
        result.hidden = false;
        status.textContent = "Your PDF is ready: " + h.plural(pages.length, "page") + ", " + h.formatSize(bytes.length) + ".";
        result.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "center" });
        link.focus({ preventScroll: true });
      } catch (err) {
        progress.hide();
        status.textContent = "The text could not be added." + (err && err.message ? " (" + err.message + ")" : "");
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
      canvas.width = canvas.height = 0;
      KEYS.forEach(function (k) { marks[k].hidden = true; });
      editor.hidden = true;
      run.hidden = true;
      clear.hidden = true;
      drop.hidden = false;
      hideResult();
    }
    // A font to read the characters from: a lookup of what Helvetica can write.
    function prepareFont() {
      if (allowed) return Promise.resolve();
      return PDFLib.PDFDocument.create().then(function (d) { return d.embedFont(PDFLib.StandardFonts.Helvetica); }).then(function (f) {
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
        progress.set(0.8, "Preparing the preview…");
        return prepareFont().then(loadPdfJs);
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
        startInput.max = String(pageCount);
        startInput.value = "1";
        firstInput.value = "1";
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
