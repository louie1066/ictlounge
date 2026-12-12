/* Compress PDF (tools/compress-pdf.html). The visitor chooses a PDF, a method and a strength, and gets a smaller PDF to download.
   Everything runs in the browser. Nothing is uploaded.

   Two methods:
   - "Shrink the pictures" (keeps text): pdf-lib finds the JPEG pictures inside the file, the browser draws each one smaller and saves it
     again as a JPEG with a lower quality, and the new picture is used only when it really is smaller. The file is then written with
     compressed object streams. Text, links and form fields are untouched. Pictures that are not plain JPEG (PNG-style, CMYK, with a
     colour-key mask) are left as they are.
   - "Turn pages into pictures" (smallest): PDF.js (js/vendor/pdfjs-6.5.438/) draws every page as a JPEG and pdf-lib puts the pictures in a
     new PDF of the same page sizes. Text can no longer be selected or searched and links are lost, which is told to the visitor.
   If the result is not smaller than the original, no download is offered and the visitor is told why.

   Registers the "compress" starter in window.PdfToolStarters; js/pdf-tools.js (loaded after this file) starts it. */
(function () {
  "use strict";
  var me = document.currentScript;
  var PDFJS = new URL("vendor/pdfjs-6.5.438/", me ? me.src : location.href).href;   // folder of the PDF.js files
  var MAX_PIXELS = 16000000;   // largest canvas drawn, safe on phone browsers
  // Strength: JPEG quality, the longest side a shrunk picture may keep (pixels), and the sharpness of a page picture (dots per inch).
  var LEVELS = { light: { q: 0.8, side: 2400, dpi: 150 }, medium: { q: 0.65, side: 1600, dpi: 110 }, strong: { q: 0.5, side: 1100, dpi: 80 } };

  window.PdfToolStarters = window.PdfToolStarters || {};
  window.PdfToolStarters.compress = start;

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
    var methodSel = $("[data-method]"), levelSel = $("[data-level]"), methodHint = $("[data-method-hint]");
    var run = $("[data-run]"), clear = $("[data-clear]"), status = $("[data-status]");
    var result = $("[data-result]"), link = $("[data-download]");
    var progress = h.makeProgress(box);

    var fileName = "", pdfBytes = null, pageCount = 0, fileSize = 0;
    var busy = false, downloadUrl = null;
    var reduceMotion = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);

    function hideResult() {
      result.hidden = true;
      if (downloadUrl) { URL.revokeObjectURL(downloadUrl); downloadUrl = null; }
    }
    function refresh() {
      summary.textContent = fileName ? fileName + ": " + h.plural(pageCount, "page") + ", " + h.formatSize(fileSize) + "." : "";
      methodHint.textContent = methodSel.value === "pages"
        ? "Every page becomes a picture. This is the smallest result and works for scanned files, but text can no longer be selected or searched, and links stop working."
        : "Keeps text, links and forms. Only the photos inside the file are made smaller, so a file with no photos may not shrink much.";
      run.disabled = busy || !pdfBytes;
      [methodSel, levelSel].forEach(function (el) { el.disabled = busy; });
    }
    function changed() { hideResult(); status.textContent = ""; refresh(); }
    methodSel.addEventListener("change", changed);
    levelSel.addEventListener("change", changed);

    function toBlob(canvas, quality) {
      return new Promise(function (resolve) { canvas.toBlob(resolve, "image/jpeg", quality); });
    }

    // ---------- method 1: shrink the pictures ----------
    // Reads the plain value of a dictionary entry (a name such as /DeviceRGB, or the first of an ICC profile's colour spaces).
    function colourComponents(doc, dict) {
      var cs = dict.get(PDFLib.PDFName.of("ColorSpace"));
      if (cs && cs instanceof PDFLib.PDFRef) cs = doc.context.lookup(cs);
      if (cs instanceof PDFLib.PDFName) {
        var n = cs.decodeText();
        return n === "DeviceRGB" ? 3 : n === "DeviceGray" ? 1 : 0;
      }
      if (cs instanceof PDFLib.PDFArray && cs.size() === 2 && cs.lookup(0) instanceof PDFLib.PDFName && cs.lookup(0).decodeText() === "ICCBased") {
        var prof = cs.lookup(1);
        var nn = prof && prof.dict && prof.dict.lookup(PDFLib.PDFName.of("N"));
        return nn && nn.asNumber ? nn.asNumber() : 0;
      }
      return 0;   // CMYK, Indexed and the rest are left as they are
    }
    function isPlainJpeg(doc, obj) {
      if (!(obj instanceof PDFLib.PDFRawStream)) return false;
      var d = obj.dict, N = PDFLib.PDFName.of;
      var sub = d.get(N("Subtype")), filter = d.get(N("Filter"));
      if (!sub || sub.decodeText() !== "Image") return false;
      if (filter instanceof PDFLib.PDFArray && filter.size() === 1) filter = filter.lookup(0);   // [/DCTDecode] means the same as /DCTDecode
      if (!(filter instanceof PDFLib.PDFName) || filter.decodeText() !== "DCTDecode") return false;
      if (d.has(N("Mask")) || d.has(N("Decode")) || d.has(N("DecodeParms"))) return false;
      var im = d.get(N("ImageMask")); if (im && String(im) === "true") return false;
      var bpc = d.lookup(N("BitsPerComponent"));
      if (bpc && bpc.asNumber && bpc.asNumber() !== 8) return false;
      return colourComponents(doc, d) > 0;
    }

    async function shrinkPictures(level) {
      var doc = await PDFLib.PDFDocument.load(pdfBytes);
      var ctx = doc.context, N = PDFLib.PDFName.of;
      var list = ctx.enumerateIndirectObjects().filter(function (pair) { return isPlainJpeg(doc, pair[1]); });
      var changedCount = 0, canvas = document.createElement("canvas");
      for (var i = 0; i < list.length; i++) {
        var ref = list[i][0], obj = list[i][1], d = obj.dict;
        progress.set(0.05 + 0.8 * i / list.length, "Shrinking picture " + (i + 1) + " of " + list.length + "…");
        await h.wait(0);
        try {
          var w = d.lookup(N("Width")).asNumber(), hh = d.lookup(N("Height")).asNumber();
          var bmp = await createImageBitmap(new Blob([obj.contents], { type: "image/jpeg" }), { imageOrientation: "none" });
          var scale = Math.min(1, level.side / Math.max(bmp.width, bmp.height));
          var nw = Math.max(1, Math.round(bmp.width * scale)), nh = Math.max(1, Math.round(bmp.height * scale));
          canvas.width = nw; canvas.height = nh;
          var c2 = canvas.getContext("2d");
          c2.fillStyle = "#ffffff"; c2.fillRect(0, 0, nw, nh);
          c2.drawImage(bmp, 0, 0, nw, nh);
          bmp.close();
          var blob = await toBlob(canvas, level.q);
          if (!blob || blob.size >= obj.contents.length * 0.95) continue;   // not worth changing
          var bytes = new Uint8Array(await blob.arrayBuffer());
          var entries = { Type: "XObject", Subtype: "Image", Width: nw, Height: nh, ColorSpace: "DeviceRGB", BitsPerComponent: 8, Filter: "DCTDecode" };
          var smask = d.get(N("SMask"));
          var dict = ctx.obj(entries);
          if (smask) dict.set(N("SMask"), smask);
          ctx.assign(ref, PDFLib.PDFRawStream.of(dict, bytes));
          changedCount++;
        } catch (e) { /* this picture stays as it was */ }
      }
      canvas.width = canvas.height = 0;
      progress.set(0.9, "Writing the new file…");
      await h.wait(0);
      var out = await doc.save({ useObjectStreams: true });
      return { bytes: out, none: changedCount === 0, note: h.plural(changedCount, "picture") + " made smaller." };
    }

    // ---------- method 2: turn pages into pictures ----------
    async function pagesToPictures(level) {
      var lib = await loadPdfJs();
      var pdf = await lib.getDocument({ data: pdfBytes.slice(), cMapUrl: PDFJS + "cmaps/", cMapPacked: true, standardFontDataUrl: PDFJS + "standard_fonts/",
                                        wasmUrl: PDFJS + "wasm/", iccUrl: PDFJS + "iccs/", isEvalSupported: false, enableXfa: false }).promise;
      var out = await PDFLib.PDFDocument.create();
      var canvas = document.createElement("canvas");
      try {
        for (var n = 1; n <= pdf.numPages; n++) {
          progress.set(0.05 + 0.85 * (n - 1) / pdf.numPages, "Page " + n + " of " + pdf.numPages + "…");
          await h.wait(0);
          var page = await pdf.getPage(n);
          var base = page.getViewport({ scale: 1 });   // the page as shown, in points
          var k = level.dpi / 72;
          if (base.width * k * base.height * k > MAX_PIXELS) k = Math.sqrt(MAX_PIXELS / (base.width * base.height));
          var vp = page.getViewport({ scale: k });
          canvas.width = Math.max(1, Math.floor(vp.width)); canvas.height = Math.max(1, Math.floor(vp.height));
          await page.render({ canvas: canvas, canvasContext: canvas.getContext("2d"), viewport: vp, background: "#ffffff" }).promise;
          page.cleanup();
          var blob = await toBlob(canvas, level.q);
          var img = await out.embedJpg(new Uint8Array(await blob.arrayBuffer()));
          var p = out.addPage([base.width, base.height]);
          p.drawImage(img, { x: 0, y: 0, width: base.width, height: base.height });
        }
      } finally {
        canvas.width = canvas.height = 0;
        pdf.loadingTask.destroy();
      }
      progress.set(0.92, "Writing the new file…");
      await h.wait(0);
      return { bytes: await out.save({ useObjectStreams: true }), note: "Every page is now a picture, so text cannot be selected." };
    }

    // ---------- saving ----------
    async function save() {
      if (busy || !pdfBytes) return;
      busy = true;
      hideResult();
      refresh();
      status.textContent = "Making the file smaller…";
      var started = Date.now();
      progress.show("load", "Making the file smaller…");
      try {
        var level = LEVELS[levelSel.value] || LEVELS.medium;
        var res = methodSel.value === "pages" ? await pagesToPictures(level) : await shrinkPictures(level);
        await progress.finish(started);
        progress.hide();
        var after = res.bytes.length;
        if (res.none) {
          status.textContent = "No pictures in this file could be made smaller, so its size stays the same. Try a stronger setting, or the method that turns pages into pictures.";
        } else if (after >= fileSize) {
          status.textContent = "This file could not be made smaller (" + h.formatSize(fileSize) + " before, " + h.formatSize(after) + " after). " +
            (methodSel.value === "pages" ? "Its pages are already small." : "Try a stronger setting, or the method that turns pages into pictures.");
        } else {
          downloadUrl = URL.createObjectURL(new Blob([res.bytes], { type: "application/pdf" }));
          var name = fileName.replace(/\.pdf$/i, "") + "-compressed.pdf";
          link.href = downloadUrl;
          link.download = name;
          link.textContent = "Download " + name;
          result.hidden = false;
          var saved = Math.round(100 * (1 - after / fileSize));
          status.textContent = "Your PDF is ready: " + h.formatSize(fileSize) + " down to " + h.formatSize(after) + " (" + Math.max(saved, 1) + "% smaller). " + res.note;
          result.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "center" });
          link.focus({ preventScroll: true });
        }
      } catch (err) {
        progress.hide();
        var text = String((err && err.name) || "") + " " + String((err && err.message) || "");
        status.textContent = /import|module|fetch|network/i.test(text)
          ? "The page viewer could not be loaded. Check your connection and try again."
          : "The file could not be made smaller." + (err && err.message ? " (" + err.message + ")" : "");
      }
      busy = false;
      refresh();
    }
    run.addEventListener("click", save);

    // ---------- opening a file ----------
    function reset() {
      pdfBytes = null; pageCount = 0; fileSize = 0; fileName = "";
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
      var bytes = null;
      h.readBytes(file, function (loaded) { progress.set(0.8 * loaded / (file.size || 1)); }).then(function (buf) {
        bytes = new Uint8Array(buf);
        return PDFLib.PDFDocument.load(bytes);   // checks now that the file can be changed (not protected)
      }).then(function (doc) {
        pdfBytes = bytes;
        pageCount = doc.getPageCount();
        fileName = file.name;
        fileSize = file.size;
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
        if (/encrypt|password/i.test(text)) reason = " is protected with a password, so it cannot be changed.";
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
  }
})();
