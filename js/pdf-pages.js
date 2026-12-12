/* Rotate and Delete PDF Pages (tools/rotate-delete-pdf.html). Shows a small picture of every page; the visitor turns pages
   left or right and marks pages for deletion, then saves a new PDF. Everything runs in the browser. Nothing is uploaded.

   - PDF.js (js/vendor/pdfjs-6.5.438/) draws the thumbnails. Each is drawn only when it scrolls near the screen, one at a time,
     so a long PDF does not use much memory at once. It is loaded only when a file is chosen.
   - Each page keeps two things: `turn` (0, 90, 180 or 270 degrees added by the visitor) and `gone` (marked for deletion).
     The thumbnail is turned with CSS, so turning is instant and the page is not drawn again.
   - Save PDF uses pdf-lib: the turn is added to the page's own /Rotate value, and deleted pages are removed.

   Registers the "pages" starter in window.PdfToolStarters; js/pdf-tools.js (loaded after this file) starts it. */
(function () {
  "use strict";
  var me = document.currentScript;
  var PDFJS = new URL("vendor/pdfjs-6.5.438/", me ? me.src : location.href).href;   // folder of the PDF.js files
  var THUMB = 150;   // longest side of a thumbnail, in CSS pixels

  window.PdfToolStarters = window.PdfToolStarters || {};
  window.PdfToolStarters.pages = start;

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
    var editor = $("[data-editor]"), grid = $("[data-grid]"), summary = $("[data-summary]");
    var allLeft = $("[data-all-left]"), allRight = $("[data-all-right]"), resetBtn = $("[data-reset]");
    var run = $("[data-run]"), clear = $("[data-clear]"), status = $("[data-status]");
    var result = $("[data-result]"), link = $("[data-download]");
    var progress = h.makeProgress(box);

    var fileName = "", pdfBytes = null, pdfDoc = null;
    var pages = [];   // { turn, gone, card, wrap, canvas, drawn }
    var busy = false, dirty = false, downloadUrl = null, observer = null, queue = [], drawing = false, generation = 0;

    function hideResult() {
      result.hidden = true;
      if (downloadUrl) { URL.revokeObjectURL(downloadUrl); downloadUrl = null; }
    }
    function changed() { dirty = true; hideResult(); refresh(); }
    function kept() { return pages.filter(function (p) { return !p.gone; }).length; }

    // Updates the summary line, the buttons and the look of every card.
    function refresh() {
      var left = kept(), turned = pages.filter(function (p) { return !p.gone && p.turn; }).length;
      summary.textContent = h.plural(pages.length, "page") + ": " + left + " to keep, " + (pages.length - left) + " to delete, " +
        turned + " turned.";
      run.disabled = busy || left === 0 || !dirty;
      resetBtn.disabled = busy || !dirty;
      if (left === 0) status.textContent = "At least one page must stay. Press Restore on a page.";
      else if (/At least one page/.test(status.textContent)) status.textContent = "";
      pages.forEach(function (p) {
        p.card.classList.toggle("is-gone", p.gone);
        p.wrap.style.transform = "rotate(" + p.turn + "deg)";
        p.del.textContent = p.gone ? "Restore" : "Delete";
        p.del.setAttribute("aria-label", (p.gone ? "Restore page " : "Delete page ") + p.number);
        p.left.disabled = p.right.disabled = p.gone || busy;
        p.del.disabled = busy;
      });
    }

    // ---------- thumbnails ----------
    // Pages are drawn one after another, nearest the screen first, as the visitor scrolls.
    function pump() {
      if (drawing || !queue.length) return;
      var p = queue.shift(), gen = generation;
      if (p.drawn) { pump(); return; }
      drawing = true;
      pdfDoc.getPage(p.number).then(function (page) {
        if (gen !== generation) return;
        var base = page.getViewport({ scale: 1 });
        var fit = THUMB / Math.max(base.width, base.height);
        var ratio = Math.min(window.devicePixelRatio || 1, 2);
        var vp = page.getViewport({ scale: fit * ratio });
        p.canvas.width = Math.floor(vp.width);
        p.canvas.height = Math.floor(vp.height);
        p.canvas.style.width = Math.round(base.width * fit) + "px";
        p.canvas.style.height = Math.round(base.height * fit) + "px";
        p.canvas.setAttribute("aria-hidden", "true");
        return page.render({ canvas: p.canvas, canvasContext: p.canvas.getContext("2d"), viewport: vp }).promise.then(function () {
          p.drawn = true;
          p.wrap.classList.add("is-drawn");
          page.cleanup();
        });
      }).catch(function () {
        p.wrap.classList.add("is-failed");   // the page still keeps its place and buttons
      }).then(function () {
        drawing = false;
        pump();
      });
    }
    function want(p) {
      if (p.drawn || queue.indexOf(p) >= 0) return;
      queue.push(p);
      pump();
    }

    function build() {
      grid.textContent = "";
      pages = [];
      if (observer) observer.disconnect();
      observer = "IntersectionObserver" in window ? new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) { want(e.target.__page); observer.unobserve(e.target); }
        });
      }, { rootMargin: "400px 0px" }) : null;
      for (var n = 1; n <= pdfDoc.numPages; n++) {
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
        label.textContent = "Page " + n;
        var actions = document.createElement("div");
        actions.className = "pp-actions";
        var p = { number: n, turn: 0, gone: false, card: li, wrap: wrap, canvas: canvas, drawn: false };
        p.left = button("↶", "Turn page " + n + " left");
        p.right = button("↷", "Turn page " + n + " right");
        p.del = button("Delete", "Delete page " + n);
        p.left.className += " pp-turn";
        p.right.className += " pp-turn";
        p.left.addEventListener("click", turnBy.bind(null, p, -90));
        p.right.addEventListener("click", turnBy.bind(null, p, 90));
        p.del.addEventListener("click", function (page) { page.gone = !page.gone; changed(); }.bind(null, p));
        actions.appendChild(p.left); actions.appendChild(p.right); actions.appendChild(p.del);
        li.appendChild(thumb); li.appendChild(label); li.appendChild(actions);
        li.__page = p;
        grid.appendChild(li);
        pages.push(p);
        if (observer) observer.observe(li); else want(p);
      }
    }
    function button(text, label) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "pdf-small";
      b.textContent = text;
      b.setAttribute("aria-label", label);
      return b;
    }
    function turnBy(p, degrees) {
      if (busy || p.gone) return;
      p.turn = ((p.turn + degrees) % 360 + 360) % 360;
      changed();
    }
    allLeft.addEventListener("click", function () { pages.forEach(function (p) { if (!p.gone) p.turn = (p.turn + 270) % 360; }); changed(); });
    allRight.addEventListener("click", function () { pages.forEach(function (p) { if (!p.gone) p.turn = (p.turn + 90) % 360; }); changed(); });
    resetBtn.addEventListener("click", function () {
      pages.forEach(function (p) { p.turn = 0; p.gone = false; });
      dirty = false;
      hideResult();
      status.textContent = "";
      refresh();
    });

    // ---------- saving ----------
    async function save() {
      if (busy || !pdfBytes || !kept()) return;
      busy = true;
      hideResult();
      refresh();
      status.textContent = "Saving…";
      var started = Date.now();
      progress.show("load", "Applying your changes…");
      try {
        var doc = await PDFLib.PDFDocument.load(pdfBytes);
        // Turn first, then remove from the end, so the page numbers still match while pages are being removed.
        pages.forEach(function (p, i) {
          if (p.gone || !p.turn) return;
          var page = doc.getPage(i);
          page.setRotation(PDFLib.degrees((page.getRotation().angle + p.turn) % 360));
        });
        for (var i = pages.length - 1; i >= 0; i--) if (pages[i].gone) doc.removePage(i);
        progress.set(0.6, "Writing the new file…");
        var bytes = await doc.save();
        await progress.finish(started);
        progress.hide();
        downloadUrl = URL.createObjectURL(new Blob([bytes], { type: "application/pdf" }));
        var name = fileName.replace(/\.pdf$/i, "") + "-edited.pdf";
        link.href = downloadUrl;
        link.download = name;
        link.textContent = "Download " + name;
        result.hidden = false;
        dirty = false;
        status.textContent = "Your PDF is ready: " + h.plural(kept(), "page") + ", " + h.formatSize(bytes.length) + ".";
      } catch (err) {
        progress.hide();
        status.textContent = "The PDF could not be saved." + (err && err.message ? " (" + err.message + ")" : "");
      }
      busy = false;
      refresh();
    }
    run.addEventListener("click", save);

    // ---------- opening a file ----------
    function reset() {
      generation++;
      queue = [];
      drawing = false;
      if (observer) observer.disconnect();
      if (pdfDoc) pdfDoc.destroy();
      pdfDoc = null; pdfBytes = null; pages = [];
      grid.textContent = "";
      dirty = false;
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
      }).then(function () {
        progress.set(0.8, "Preparing the pages…");
        return loadPdfJs();
      }).then(function (lib) {
        return lib.getDocument({ data: pdfBytes.slice(), cMapUrl: PDFJS + "cmaps/", cMapPacked: true, standardFontDataUrl: PDFJS + "standard_fonts/",
                                 wasmUrl: PDFJS + "wasm/", iccUrl: PDFJS + "iccs/", isEvalSupported: false, enableXfa: false }).promise;
      }).then(function (doc) {
        pdfDoc = doc;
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
        build();
        refresh();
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
      if (dirty && !window.confirm("Your changes have not been saved. Choose a different file anyway?")) return;
      reset();
      status.textContent = "";
      pick.focus();
    });
    window.addEventListener("beforeunload", function (e) {
      if (dirty) { e.preventDefault(); e.returnValue = ""; }
    });
    // Start PDF.js loading in the background once the page is idle, so opening the first file is quicker.
    setTimeout(function () { loadPdfJs().catch(function () { /* tried again when a file is chosen */ }); }, 1500);
  }
})();
