/* PDF to Images (tools/pdf-to-images.html). The visitor chooses a PDF, the picture type (JPG or PNG), the sharpness and which pages,
   and gets one picture for each page. One page downloads as a single picture; more pages download as a ZIP file.
   Everything runs in the browser. Nothing is uploaded.

   - PDF.js (js/vendor/pdfjs-6.5.438/) draws each page on a canvas, one page at a time, and the canvas is saved as JPG or PNG.
     Only one page is held as a canvas at once; the finished pictures are kept until the ZIP is made.
   - Sharpness is in dots per inch (DPI): a PDF page is measured in points, 72 to the inch, so the scale is DPI / 72.
   - Phone browsers limit the size of a canvas, so a very large page is drawn a little less sharp (MAX_PIXELS) and the visitor is told.
   - The ZIP and the page ranges use the helpers in js/pdf-tools.js (h.makeZip, h.parseRanges).

   Registers the "toimages" starter in window.PdfToolStarters; js/pdf-tools.js (loaded after this file) starts it. */
(function () {
  "use strict";
  var me = document.currentScript;
  var PDFJS = new URL("vendor/pdfjs-6.5.438/", me ? me.src : location.href).href;   // folder of the PDF.js files
  var MAX_PIXELS = 16000000;   // largest canvas drawn (about 4000 x 4000), safe on phone browsers
  var JPG_QUALITY = 0.9;

  window.PdfToolStarters = window.PdfToolStarters || {};
  window.PdfToolStarters.toimages = start;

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

  function pad(n, width) { var s = String(n); while (s.length < width) s = "0" + s; return s; }

  function start(box, h) {
    var $ = function (sel) { return box.querySelector(sel); };
    var input = $("[data-input]"), pick = $("[data-pick]"), drop = $("[data-drop]");
    var editor = $("[data-editor]"), summary = $("[data-summary]");
    var formatSel = $("[data-format]"), dpiSel = $("[data-dpi]");
    var rangesBox = $("[data-ranges-box]"), rangesInput = $("[data-ranges]");
    var run = $("[data-run]"), clear = $("[data-clear]"), status = $("[data-status]");
    var result = $("[data-result]"), link = $("[data-download]");
    var progress = h.makeProgress(box);

    var fileName = "", pdfBytes = null, pdfDoc = null, pageCount = 0;
    var busy = false, downloadUrl = null, cancelled = false;
    var reduceMotion = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);

    function hideResult() {
      result.hidden = true;
      if (downloadUrl) { URL.revokeObjectURL(downloadUrl); downloadUrl = null; }
    }
    function whichPages() { return box.querySelector('input[name="toimg-pages"]:checked').value; }

    function refresh() {
      rangesBox.hidden = whichPages() !== "some";
      summary.textContent = pdfDoc ? h.plural(pageCount, "page") + " in " + fileName + "." : "";
      run.disabled = busy || !pdfDoc;
      [formatSel, dpiSel, rangesInput].forEach(function (el) { el.disabled = busy; });
      Array.prototype.forEach.call(box.querySelectorAll('input[name="toimg-pages"]'), function (r) { r.disabled = busy; });
    }
    function changed() { hideResult(); status.textContent = ""; refresh(); }
    [formatSel, dpiSel].forEach(function (el) { el.addEventListener("change", changed); });
    Array.prototype.forEach.call(box.querySelectorAll('input[name="toimg-pages"]'), function (r) {
      r.addEventListener("change", function () { changed(); if (r.checked && r.value === "some") rangesInput.focus(); });
    });
    rangesInput.addEventListener("input", changed);
    rangesInput.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); convert(); } });

    // The list of page numbers to turn into pictures, in the order typed, each page once. Returns { error } when the text cannot be used.
    function chosenPages() {
      if (whichPages() === "all") {
        var all = [];
        for (var n = 1; n <= pageCount; n++) all.push(n);
        return { pages: all };
      }
      var parsed = h.parseRanges(rangesInput.value, pageCount);
      if (parsed.error) return parsed;
      var seen = {}, list = [];
      parsed.ranges.forEach(function (r) {
        for (var n = r[0]; n <= r[1]; n++) if (!seen[n]) { seen[n] = true; list.push(n); }
      });
      return { pages: list };
    }

    // Draws one page and returns { bytes, smaller } where smaller is true when the page had to be drawn less sharp than asked.
    async function drawPage(number, dpi, type, canvas) {
      var page = await pdfDoc.getPage(number);
      var base = page.getViewport({ scale: 1 });
      var scale = dpi / 72, smaller = false;
      var limit = Math.sqrt(MAX_PIXELS / (base.width * base.height));
      if (scale > limit) { scale = limit; smaller = true; }
      var vp = page.getViewport({ scale: scale });
      canvas.width = Math.max(1, Math.floor(vp.width));
      canvas.height = Math.max(1, Math.floor(vp.height));
      var ctx = canvas.getContext("2d");
      ctx.fillStyle = "#ffffff";   // a PDF page with no background would otherwise be see-through (black in a JPG)
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      await page.render({ canvas: canvas, canvasContext: ctx, viewport: vp, background: "#ffffff" }).promise;
      page.cleanup();
      var blob = await new Promise(function (resolve) { canvas.toBlob(resolve, type, type === "image/jpeg" ? JPG_QUALITY : undefined); });
      if (!blob) throw new Error("The picture could not be made (the page may be too large for this browser).");
      return { bytes: new Uint8Array(await h.readBytes(blob)), smaller: smaller };
    }

    async function convert() {
      if (busy || !pdfDoc) return;
      var choice = chosenPages();
      if (choice.error) { status.textContent = choice.error; rangesInput.focus(); return; }
      var list = choice.pages;
      busy = true;
      cancelled = false;
      hideResult();
      refresh();
      status.textContent = "Making the pictures…";
      var started = Date.now();
      progress.show("toimg", "Preparing…");
      var png = formatSel.value === "png";
      var type = png ? "image/png" : "image/jpeg", ext = png ? ".png" : ".jpg";
      var dpi = Number(dpiSel.value) || 150;
      var base = fileName.replace(/\.pdf$/i, "");
      var width = Math.max(2, String(pageCount).length);
      var canvas = document.createElement("canvas");
      var files = [], smaller = 0;
      try {
        for (var i = 0; i < list.length; i++) {
          progress.set(0.92 * i / list.length, "Drawing page " + list[i] + " (" + (i + 1) + " of " + list.length + ")…");
          var out = await drawPage(list[i], dpi, type, canvas);
          if (out.smaller) smaller++;
          files.push({ name: base + "-page-" + pad(list[i], width) + ext, bytes: out.bytes });
          if (cancelled) throw new Error("cancelled");
        }
        canvas.width = canvas.height = 0;
        var blob, name, message;
        if (files.length === 1) {
          blob = new Blob([files[0].bytes], { type: type });
          name = files[0].name;
          message = "Your picture is ready (" + h.formatSize(files[0].bytes.length) + ").";
        } else {
          progress.set(0.95, "Putting the pictures in a ZIP file…");
          await h.wait(0);
          var zip = h.makeZip(files);
          blob = new Blob([zip], { type: "application/zip" });
          name = base + "-images.zip";
          message = "Your ZIP file is ready: " + h.plural(files.length, "picture") + ", " + h.formatSize(zip.length) + ".";
        }
        files = null;
        if (smaller) message += " " + (smaller === 1 ? "One page was" : smaller + " pages were") +
          " very large, so " + (smaller === 1 ? "it was" : "they were") + " made a little less sharp to fit what the browser can draw.";
        await progress.finish(started);
        progress.hide();
        downloadUrl = URL.createObjectURL(blob);
        link.href = downloadUrl;
        link.download = name;
        link.textContent = "Download " + name;
        result.hidden = false;
        status.textContent = message;
        result.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "center" });
        link.focus({ preventScroll: true });
      } catch (err) {
        canvas.width = canvas.height = 0;
        progress.hide();
        if (!(err && err.message === "cancelled")) {
          status.textContent = "The pictures could not be made." + (err && err.message ? " (" + err.message + ")" : "") +
            " Try a lower sharpness or fewer pages.";
        }
      }
      busy = false;
      refresh();
    }
    run.addEventListener("click", convert);

    // ---------- opening a file ----------
    function reset() {
      cancelled = true;
      if (pdfDoc) pdfDoc.loadingTask.destroy();   // PDF.js 6: the document is closed through its loading task
      pdfDoc = null; pdfBytes = null; pageCount = 0;
      editor.hidden = true;
      run.hidden = true;
      clear.hidden = true;
      drop.hidden = false;
      hideResult();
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
        progress.set(0.8, "Reading the pages…");
        return loadPdfJs();
      }).then(function (lib) {
        return lib.getDocument({ data: pdfBytes, cMapUrl: PDFJS + "cmaps/", cMapPacked: true, standardFontDataUrl: PDFJS + "standard_fonts/",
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
        status.textContent = "";
        refresh();
      }).catch(function (err) {
        progress.hide();
        busy = false;
        var text = String((err && err.name) || "") + " " + String((err && err.message) || "");
        var reason = " could not be opened as a PDF.";
        if (/password/i.test(text)) reason = " is protected with a password, so it cannot be opened here.";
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
    refresh();
  }
})();
