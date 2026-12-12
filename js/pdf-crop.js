/* Crop PDF Pages (tools/crop-pdf.html). The visitor chooses a PDF, then says how much to cut from the top, bottom, left and right, either by
   dragging the blue edges on a preview of one page or by typing millimetres. Crop pages sets the crop box of each chosen page and gives a
   new PDF to download. Everything runs in the browser. Nothing is uploaded.

   - The four number boxes are the one source of truth. Dragging an edge writes into them; typing in them moves the edges.
   - The amounts are in millimetres on the page as it is shown (a page turned with /Rotate is shown turned). When saving, the two corners of
     the part to keep are changed back into the page's own coordinates (same method as js/pdf-watermark.js) and become the new crop box.
   - Cropping does not erase anything: the page content stays in the file, outside the crop box.
   - PDF.js (js/vendor/pdfjs-6.5.438/) draws the preview page. pdf-lib sets the crop boxes.

   Registers the "crop" starter in window.PdfToolStarters; js/pdf-tools.js (loaded after this file) starts it. */
(function () {
  "use strict";
  var me = document.currentScript;
  var PDFJS = new URL("vendor/pdfjs-6.5.438/", me ? me.src : location.href).href;   // folder of the PDF.js files
  var PREVIEW_WIDTH = 340;   // widest the preview page is drawn, in CSS pixels
  var MM = 25.4 / 72;        // millimetres in one point
  var MIN_KEEP = 10;         // the least that must stay on a page, in millimetres, in each direction
  var SIDES = ["top", "bottom", "left", "right"];

  window.PdfToolStarters = window.PdfToolStarters || {};
  window.PdfToolStarters.crop = start;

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

  function start(box, h) {
    var $ = function (sel) { return box.querySelector(sel); };
    var input = $("[data-input]"), pick = $("[data-pick]"), drop = $("[data-drop]");
    var editor = $("[data-editor]"), summary = $("[data-summary]");
    var fields = {};
    SIDES.forEach(function (side) { fields[side] = $('[data-margin="' + side + '"]'); });
    var pagesSel = $("[data-pages]"), rangesBox = $("[data-ranges-box]"), rangesInput = $("[data-ranges]");
    var sheet = $("[data-sheet]"), canvas = $("[data-canvas]"), rect = $("[data-rect]"), previewNote = $("[data-preview-note]");
    var showInput = $("[data-show]"), resetBtn = $("[data-reset]");
    var run = $("[data-run]"), clear = $("[data-clear]"), status = $("[data-status]");
    var result = $("[data-result]"), link = $("[data-download]");
    var progress = h.makeProgress(box);

    // Four dark strips over the part that will be cut away (made here, so the page file stays short).
    var shades = {};
    SIDES.forEach(function (side) {
      var el = document.createElement("div");
      el.className = "cr-shade";
      el.setAttribute("aria-hidden", "true");
      sheet.insertBefore(el, rect);
      shades[side] = el;
    });

    var fileName = "", pdfBytes = null, pdfDoc = null, pageCount = 0, sizes = [];   // sizes[n-1] = {w, h} of page n as shown, in millimetres
    var busy = false, downloadUrl = null, previewToken = 0, previewDims = null, previewTimer = 0;
    var reduceMotion = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);

    function hideResult() {
      result.hidden = true;
      if (downloadUrl) { URL.revokeObjectURL(downloadUrl); downloadUrl = null; }
    }
    function round1(n) { return Math.round(n * 10) / 10; }

    // The four amounts in millimetres, or a problem message when a box does not hold a number of 0 or more.
    function readMargins() {
      var m = { problem: "" };
      var names = { top: "top", bottom: "bottom", left: "left", right: "right" };
      for (var i = 0; i < SIDES.length; i++) {
        var raw = fields[SIDES[i]].value.trim(), n = Number(raw);
        if (raw === "" || !isFinite(n) || n < 0) { m.problem = "Type a number of millimetres (0 or more) for the " + names[SIDES[i]] + "."; return m; }
        m[SIDES[i]] = n;
      }
      return m;
    }

    // The settings as they are now. "problem" is empty when all is well; "none" is true while nothing is cut.
    function settings() {
      var s = readMargins();
      s.pages = [];
      s.none = false;
      if (s.problem) return s;
      if (pagesSel.value === "some") {
        var parsed = h.parseRanges(rangesInput.value, pageCount);
        if (parsed.error) { s.problem = parsed.error; return s; }
        var seen = {};
        parsed.ranges.forEach(function (r) { for (var p = r[0]; p <= r[1]; p++) if (!seen[p]) { seen[p] = true; s.pages.push(p); } });
        s.pages.sort(function (a, b) { return a - b; });
      } else {
        for (var n = 1; n <= pageCount; n++) s.pages.push(n);
      }
      if (s.top + s.bottom + s.left + s.right === 0) { s.none = true; return s; }
      for (var k = 0; k < s.pages.length; k++) {
        var sz = sizes[s.pages[k] - 1];
        if (s.left + s.right > sz.w - MIN_KEEP) { s.problem = "Page " + s.pages[k] + " is only " + round1(sz.w) + " mm wide, so the left and right cuts are too big."; return s; }
        if (s.top + s.bottom > sz.h - MIN_KEEP) { s.problem = "Page " + s.pages[k] + " is only " + round1(sz.h) + " mm high, so the top and bottom cuts are too big."; return s; }
      }
      return s;
    }

    function refresh() {
      var s = settings();
      var text = h.plural(pageCount, "page") + ". ";
      if (s.problem) text += s.problem;
      else if (s.none) text += "Drag the blue edges on the preview, or type how much to cut from each side.";
      else text += "The cut goes on " + h.plural(s.pages.length, "page") + ".";
      summary.textContent = text;
      run.disabled = busy || !pdfDoc || !!s.problem || s.none || !s.pages.length;
      drawRect();
      return s;
    }

    // ---------- the preview ----------
    // Puts the blue frame and the dark strips where the cut will be on the page shown (as percentages, so the preview can change size).
    function drawRect() {
      if (!previewDims) return;
      var m = readMargins(), W = previewDims.wMm, H = previewDims.hMm;
      var t = 0, b = 0, l = 0, r = 0;
      if (!m.problem) {
        t = Math.min(m.top, H); b = Math.min(m.bottom, H - t); l = Math.min(m.left, W); r = Math.min(m.right, W - l);
      }
      var pt = t / H * 100, pb = b / H * 100, pl = l / W * 100, pr = r / W * 100;
      rect.style.top = pt + "%"; rect.style.bottom = pb + "%"; rect.style.left = pl + "%"; rect.style.right = pr + "%";
      var st = shades.top.style, sb = shades.bottom.style, sl = shades.left.style, sr = shades.right.style;
      st.cssText = "left:0;right:0;top:0;height:" + pt + "%";
      sb.cssText = "left:0;right:0;bottom:0;height:" + pb + "%";
      sl.cssText = "left:0;top:" + pt + "%;bottom:" + pb + "%;width:" + pl + "%";
      sr.cssText = "right:0;top:" + pt + "%;bottom:" + pb + "%;width:" + pr + "%";
    }

    function schedulePreview() {
      clearTimeout(previewTimer);
      previewTimer = setTimeout(renderPreview, 250);
    }
    function shownPage() {
      var n = Math.round(Number(showInput.value));
      if (!isFinite(n) || n < 1) n = 1;
      return Math.min(n, pageCount || 1);
    }
    function renderPreview() {
      if (!pdfDoc) return;
      var number = shownPage();
      if (previewDims && previewDims.number === number) return;
      var token = ++previewToken;
      previewNote.textContent = "Preview of page " + number;
      pdfDoc.getPage(number).then(function (page) {
        if (token !== previewToken) return;
        var base = page.getViewport({ scale: 1 });   // the page as it is shown, so a turned page is turned here too
        var width = Math.max(160, Math.min(PREVIEW_WIDTH, (box.clientWidth || PREVIEW_WIDTH) - 48));
        var ratio = Math.min(window.devicePixelRatio || 1, 2);
        var vp = page.getViewport({ scale: width / base.width * ratio });
        canvas.width = Math.floor(vp.width);
        canvas.height = Math.floor(vp.height);
        canvas.style.width = width + "px";
        canvas.style.height = Math.round(base.height * width / base.width) + "px";
        return page.render({ canvas: canvas, canvasContext: canvas.getContext("2d"), viewport: vp }).promise.then(function () {
          if (token !== previewToken) return;
          previewDims = { wMm: base.width * MM, hMm: base.height * MM, number: number };
          page.cleanup();
          sheet.classList.add("is-ready");
          drawRect();
        });
      }).catch(function () {
        if (token === previewToken) { previewDims = null; sheet.classList.remove("is-ready"); previewNote.textContent = "The preview could not be drawn, but the pages can still be cropped by typing the amounts."; }
      });
    }

    function changed() {
      hideResult();
      status.textContent = "";
      refresh();
    }
    SIDES.forEach(function (side) { fields[side].addEventListener("input", changed); });
    rangesInput.addEventListener("input", changed);
    pagesSel.addEventListener("change", function () {
      rangesBox.hidden = pagesSel.value !== "some";
      if (!rangesBox.hidden) rangesInput.focus();
      changed();
    });
    showInput.addEventListener("input", function () { if (showInput.value !== "") schedulePreview(); });
    showInput.addEventListener("change", function () { showInput.value = shownPage(); schedulePreview(); });
    resetBtn.addEventListener("click", function () {
      SIDES.forEach(function (side) { fields[side].value = "0"; });
      changed();
    });

    // ---------- dragging the edges ----------
    // The edge letters say which sides move: n = top, s = bottom, w = left, e = right; a corner moves two sides.
    var drag = null;
    Array.prototype.forEach.call(box.querySelectorAll("[data-edge]"), function (handle) {
      handle.addEventListener("pointerdown", function (e) {
        if (!previewDims || busy) return;
        var m = readMargins();
        if (m.problem) { SIDES.forEach(function (side) { fields[side].value = "0"; }); m = readMargins(); }
        var box0 = sheet.getBoundingClientRect();
        drag = { edge: handle.getAttribute("data-edge"), x: e.clientX, y: e.clientY, m: m, w: box0.width, hgt: box0.height, id: e.pointerId, el: handle };
        handle.setPointerCapture(e.pointerId);
        e.preventDefault();
      });
      handle.addEventListener("pointermove", function (e) {
        if (!drag || drag.id !== e.pointerId) return;
        var W = previewDims.wMm, H = previewDims.hMm;
        var dx = (e.clientX - drag.x) / drag.w * W, dy = (e.clientY - drag.y) / drag.hgt * H;
        var m = { top: drag.m.top, bottom: drag.m.bottom, left: drag.m.left, right: drag.m.right };
        var edge = drag.edge;
        if (edge.indexOf("n") >= 0) m.top = Math.max(0, Math.min(drag.m.top + dy, H - m.bottom - MIN_KEEP));
        if (edge.indexOf("s") >= 0) m.bottom = Math.max(0, Math.min(drag.m.bottom - dy, H - m.top - MIN_KEEP));
        if (edge.indexOf("w") >= 0) m.left = Math.max(0, Math.min(drag.m.left + dx, W - m.right - MIN_KEEP));
        if (edge.indexOf("e") >= 0) m.right = Math.max(0, Math.min(drag.m.right - dx, W - m.left - MIN_KEEP));
        SIDES.forEach(function (side) { fields[side].value = String(round1(m[side])); });
        changed();
      });
      function end(e) {
        if (drag && drag.id === e.pointerId) { drag = null; }
      }
      handle.addEventListener("pointerup", end);
      handle.addEventListener("pointercancel", end);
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
      return { x: cb.x + ux, y: cb.y + uy };
    }

    async function save() {
      if (busy || !pdfBytes) return;
      var s = refresh();
      if (s.problem || s.none) { status.textContent = s.problem || "Set how much to cut first."; return; }
      busy = true;
      hideResult();
      refresh();
      status.textContent = "Cropping the pages…";
      var started = Date.now();
      progress.show("load", "Cropping the pages…");
      try {
        var doc = await PDFLib.PDFDocument.load(pdfBytes);
        var pages = doc.getPages();
        var pt = 1 / MM;   // points in one millimetre
        for (var n = 0; n < s.pages.length; n++) {
          var page = pages[s.pages[n] - 1];
          var turn = ((page.getRotation().angle % 360) + 360) % 360;
          var cb = page.getCropBox();
          var vw = turn === 90 || turn === 270 ? cb.height : cb.width, vh = turn === 90 || turn === 270 ? cb.width : cb.height;
          // the two opposite corners of the part to keep, on the page as shown
          var a = toPage(page, s.left * pt, s.bottom * pt);
          var b = toPage(page, vw - s.right * pt, vh - s.top * pt);
          var x = Math.min(a.x, b.x), y = Math.min(a.y, b.y);
          page.setCropBox(x, y, Math.abs(b.x - a.x), Math.abs(b.y - a.y));
          if (n % 50 === 0) { progress.set(0.8 * n / s.pages.length); await h.wait(0); }   // lets the bar be drawn
        }
        progress.set(0.85, "Writing the new file…");
        var bytes = await doc.save();
        await progress.finish(started);
        progress.hide();
        downloadUrl = URL.createObjectURL(new Blob([bytes], { type: "application/pdf" }));
        var name = fileName.replace(/\.pdf$/i, "") + "-cropped.pdf";
        link.href = downloadUrl;
        link.download = name;
        link.textContent = "Download " + name;
        result.hidden = false;
        status.textContent = "Your PDF is ready: " + h.plural(pages.length, "page") + ", " + h.formatSize(bytes.length) + ".";
        result.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "center" });
        link.focus({ preventScroll: true });
      } catch (err) {
        progress.hide();
        status.textContent = "The pages could not be cropped." + (err && err.message ? " (" + err.message + ")" : "");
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
      pdfDoc = null; pdfBytes = null; pageCount = 0; previewDims = null; sizes = [];
      canvas.width = canvas.height = 0;
      sheet.classList.remove("is-ready");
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
        return PDFLib.PDFDocument.load(pdfBytes);   // checks now that the file can be saved later (not protected)
      }).then(function (doc) {
        // the size of every page as it is shown (a turned page has its width and height swapped), in millimetres
        sizes = doc.getPages().map(function (p) {
          var turn = ((p.getRotation().angle % 360) + 360) % 360, cb = p.getCropBox();
          var sideways = turn === 90 || turn === 270;
          return { w: (sideways ? cb.height : cb.width) * MM, h: (sideways ? cb.width : cb.height) * MM };
        });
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
        SIDES.forEach(function (side) { fields[side].value = "0"; });
        pagesSel.value = "all";
        rangesBox.hidden = true;
        rangesInput.value = "";
        showInput.value = "1";
        showInput.max = String(pageCount);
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
