/* Organise PDF Pages (tools/organise-pdf.html). Shows a small picture of every page; the visitor moves pages earlier or later
   (arrow buttons, or dragging with a mouse), turns them left or right and marks pages for deletion, then saves a new PDF.
   Everything runs in the browser. Nothing is uploaded.

   - PDF.js (js/vendor/pdfjs-6.5.438/) draws the thumbnails. Each is drawn only when it scrolls near the screen, one at a time,
     so a long PDF does not use much memory at once. It is loaded only when a file is chosen.
   - Each page keeps two things: `turn` (0, 90, 180 or 270 degrees added by the visitor) and `gone` (marked for deletion).
     The thumbnail is turned with CSS, so turning is instant and the page is not drawn again.
   - The order of the cards on screen is the order of the saved pages (the `pages` list is read back from the cards).
   - Save PDF uses pdf-lib: the turn is added to the page's own /Rotate value, then every page is taken out of the file and the
     kept ones are put back in the new order, so deleted pages are left out.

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
    // True when the pages are no longer in their first order.
    function orderChanged() { return pages.some(function (p, i) { return p.number !== i + 1; }); }
    // The cards are the truth for the order: read the list back from them after any move.
    function syncOrder() { pages = Array.prototype.map.call(grid.children, function (li) { return li.__page; }); }

    // Updates the summary line, the buttons and the look of the cards. Each card remembers what it last showed (p.shown), so only
    // the cards that changed are touched. With hundreds of pages this keeps moving pages smooth.
    var refreshFrame = 0;
    function scheduleRefresh() {
      if (!refreshFrame) refreshFrame = requestAnimationFrame(function () { refreshFrame = 0; refresh(); });
    }
    function refresh() {
      var left = 0, turned = 0, moved = false, touched = false, place = 0, last = pages.length - 1;
      pages.forEach(function (p, i) {
        if (p.number !== i + 1) moved = true;
        if (p.gone || p.turn) touched = true;
        if (!p.gone) { left++; if (p.turn) turned++; }
      });
      summary.textContent = h.plural(pages.length, "page") + ": " + left + " to keep, " + (pages.length - left) + " to delete, " +
        turned + " turned" + (moved ? ", order changed." : ".");
      run.disabled = busy || left === 0 || !dirty;
      resetBtn.disabled = busy || !(moved || touched);
      if (left === 0) status.textContent = "At least one page must stay. Press Restore on a page.";
      else if (/At least one page/.test(status.textContent)) status.textContent = "";
      pages.forEach(function (p, i) {
        if (!p.gone) place++;
        var sig = (p.gone ? "g" + p.number : place) + "|" + (place !== p.number) + "|" + p.turn + "|" + (i === 0) + "|" + (i === last) + "|" + busy;
        if (p.shown === sig) return;
        p.shown = sig;
        // The number is the page's place in the saved file; "was" shows the old number when it has changed.
        p.label.textContent = p.gone ? "Deleted (was page " + p.number + ")" : "Page " + place;
        if (!p.gone && place !== p.number) {
          var was = document.createElement("span");
          was.className = "pp-was";
          was.textContent = " (was " + p.number + ")";
          p.label.appendChild(was);
        }
        var name = p.gone ? "page " + p.number : "page " + place;
        p.left.setAttribute("aria-label", "Turn " + name + " left");
        p.right.setAttribute("aria-label", "Turn " + name + " right");
        p.earlier.setAttribute("aria-label", "Move " + name + " earlier");
        p.later.setAttribute("aria-label", "Move " + name + " later");
        p.earlier.disabled = busy || p.gone || i === 0;   // a deleted page has no place to move from
        p.later.disabled = busy || p.gone || i === last;
        p.card.classList.toggle("is-gone", p.gone);
        p.wrap.style.transform = "rotate(" + p.turn + "deg)";
        p.del.textContent = p.gone ? "Restore" : "Delete";
        p.del.setAttribute("aria-label", (p.gone ? "Restore " : "Delete ") + name);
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
    // A picture that has scrolled far away is cleared, so a very long PDF does not fill the browser's memory.
    // The box keeps its size (the canvas keeps its CSS width and height) and the picture is drawn again when it comes back.
    function release(p) {
      var at = queue.indexOf(p);
      if (at >= 0) queue.splice(at, 1);
      if (!p.drawn) return;
      p.canvas.width = p.canvas.height = 0;
      p.drawn = false;
      p.wrap.classList.remove("is-drawn");
    }

    function build() {
      grid.textContent = "";
      pages = [];
      if (observer) observer.disconnect();
      observer = "IntersectionObserver" in window ? new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) want(e.target.__page); else release(e.target.__page);
        });
      }, { rootMargin: "1200px 0px" }) : null;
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
        var p = { number: n, turn: 0, gone: false, card: li, wrap: wrap, canvas: canvas, drawn: false, label: label };
        p.earlier = button("←", "Move page " + n + " earlier");
        p.later = button("→", "Move page " + n + " later");
        p.left = button("↶", "Turn page " + n + " left");
        p.right = button("↷", "Turn page " + n + " right");
        p.del = button("Delete", "Delete page " + n);
        [p.earlier, p.later, p.left, p.right].forEach(function (b) { b.className += " pp-turn"; });
        p.earlier.addEventListener("click", moveBy.bind(null, p, -1));
        p.later.addEventListener("click", moveBy.bind(null, p, 1));
        p.left.addEventListener("click", turnBy.bind(null, p, -90));
        p.right.addEventListener("click", turnBy.bind(null, p, 90));
        p.del.addEventListener("click", function (page) { page.gone = !page.gone; changed(); }.bind(null, p));
        var moves = document.createElement("div"), turns = document.createElement("div");
        moves.className = turns.className = "pp-pair";
        moves.appendChild(p.earlier); moves.appendChild(p.later);
        turns.appendChild(p.left); turns.appendChild(p.right);
        actions.appendChild(moves); actions.appendChild(turns); actions.appendChild(p.del);
        thumb.addEventListener("pointerdown", startDrag.bind(null, p));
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
    var reduceMotion = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);

    // Puts `card` before `ref` (or last when ref is null). The cards that slide along to make room glide into their new places:
    // note where they were, make the move, then start each one back at its old place and let it go (the "FLIP" way).
    function placeCard(card, ref) {
      var from = pages.indexOf(card.__page), to = ref ? pages.indexOf(ref.__page) : pages.length;
      var lo = Math.min(from, to), hi = Math.max(from, to);
      var slide = (reduceMotion || hi - lo > 80) ? [] :
        pages.slice(lo, hi + 1).map(function (q) { return q.card; }).filter(function (c) { return c !== card; });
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

    // Dragging with a mouse or pen. The card being dragged follows the pointer, the other cards glide out of the way, and the
    // page scrolls by itself when the pointer is near the top or bottom of the window, so a page can be taken a long way.
    // On a touch screen, press and hold a page for a moment (it lifts and the phone buzzes), then drag it. A quick swipe still
    // scrolls the page as usual, and the arrow buttons still work.
    var dragging = null;
    function blockScroll(e) { if (dragging && dragging.moved && e.cancelable) e.preventDefault(); }
    function blockMenu(e) { if (dragging) e.preventDefault(); }
    function liftCard() {
      var d = dragging;
      if (!d || d.moved) return;
      d.moved = true;
      d.page.card.classList.add("is-dragging");
      document.body.classList.add("pp-dragging");
      if (navigator.vibrate) { try { navigator.vibrate(15); } catch (err) { /* not allowed: carry on */ } }
      requestDragFrame();
    }
    function startDrag(p, e) {
      if (busy || (e.pointerType === "mouse" && e.button !== 0)) return;
      var r = p.card.getBoundingClientRect();
      dragging = { page: p, moved: false, x: e.clientX, y: e.clientY, px: e.clientX, py: e.clientY,
                   offX: e.clientX - r.left, offY: e.clientY - r.top, frame: 0, timer: 0, touch: e.pointerType === "touch" };
      if (dragging.touch) {
        dragging.timer = setTimeout(liftCard, 350);   // held still long enough: pick the page up
        document.addEventListener("touchmove", blockScroll, { passive: false });
        document.addEventListener("contextmenu", blockMenu);
        document.addEventListener("pointermove", dragMove);
        document.addEventListener("pointerup", dragEnd);
        document.addEventListener("pointercancel", dragEnd);
        return;   // no preventDefault here, so a quick swipe can still scroll
      }
      // The listeners are on the document, not on the picture: moving a card in the page makes the browser let go of
      // the pointer, so a listener on the card would stop hearing from it.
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
      if (!d.moved && d.touch) {
        // moved before the hold finished: the visitor is scrolling, so let go of the page
        if (Math.abs(d.px - d.x) + Math.abs(d.py - d.y) > 12) dragEnd();
        return;
      }
      if (!d.moved) {
        if (Math.abs(d.px - d.x) + Math.abs(d.py - d.y) < 6) return;   // still a click
        d.moved = true;
        d.page.card.classList.add("is-dragging");
        document.body.classList.add("pp-dragging");
      }
      requestDragFrame();
    }
    // Once per screen frame: scroll if the pointer is near an edge, swap places with the card under the pointer, and keep the
    // dragged card under the pointer.
    function dragFrame() {
      var d = dragging;
      if (!d) return;
      d.frame = 0;
      var card = d.page.card, speed = 0, edge = 90, vh = window.innerHeight;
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
      document.removeEventListener("touchmove", blockScroll);
      document.removeEventListener("contextmenu", blockMenu);
      clearTimeout(d.timer);
      if (d.frame) cancelAnimationFrame(d.frame);
      document.body.classList.remove("pp-dragging");
      if (!d.moved) return;
      var card = d.page.card;
      card.classList.remove("is-dragging");
      card.classList.add("is-dropping");
      card.style.transition = reduceMotion ? "" : "transform 160ms ease";   // glides from where it was dropped into its place
      card.style.transform = "";
      setTimeout(function () { card.style.transition = ""; card.classList.remove("is-dropping"); }, 200);
      changed();
    }

    allLeft.addEventListener("click", function () { pages.forEach(function (p) { if (!p.gone) p.turn = (p.turn + 270) % 360; }); changed(); });
    allRight.addEventListener("click", function () { pages.forEach(function (p) { if (!p.gone) p.turn = (p.turn + 90) % 360; }); changed(); });
    resetBtn.addEventListener("click", function () {
      pages.sort(function (a, b) { return a.number - b.number; });
      pages.forEach(function (p) { p.turn = 0; p.gone = false; grid.appendChild(p.card); });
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
        // Turn the pages first. Then take every page out of the file and put the kept ones back in the new order.
        var original = doc.getPages();
        pages.forEach(function (p) {
          if (p.gone || !p.turn) return;
          var page = original[p.number - 1];
          page.setRotation(PDFLib.degrees((page.getRotation().angle + p.turn) % 360));
        });
        for (var i = original.length - 1; i >= 0; i--) doc.removePage(i);
        pages.forEach(function (p) { if (!p.gone) doc.addPage(original[p.number - 1]); });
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
        // On a long PDF the visitor may be a long way down: bring the download button into view and give it the focus.
        result.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "center" });
        link.focus({ preventScroll: true });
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
      if (pdfDoc) pdfDoc.loadingTask.destroy();   // PDF.js 6: the document is closed through its loading task
      pdfDoc = null; pdfBytes = null; pages = [];
      grid.textContent = "";
      dirty = false;
      editor.hidden = true;
      box.classList.remove("has-file");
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
        box.classList.add("has-file");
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
      function choose() {
        reset();
        status.textContent = "";
        pick.focus();
      }
      if (!dirty) { choose(); return; }
      window.siteConfirm({ title: "Choose a different file?", message: "Your changes have not been saved. If you choose a different file, they will be lost.", confirmText: "Yes, choose a different file" })
        .then(function (ok) { if (ok) { choose(); } });
    });
    window.addEventListener("beforeunload", function (e) {
      if (dirty) { e.preventDefault(); e.returnValue = ""; }
    });
    // Start PDF.js loading in the background once the page is idle, so opening the first file is quicker.
    setTimeout(function () { loadPdfJs().catch(function () { /* tried again when a file is chosen */ }); }, 1500);
  }
})();
