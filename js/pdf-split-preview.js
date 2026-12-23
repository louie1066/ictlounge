/* Split PDF: shows pictures of the pages that will be saved, before the visitor presses Split PDF.
   js/pdf-tools.js calls window.PdfSplitPreview(box, loadPdfJs, pdfjsFolder) and gets { show(bytes, jobs), hide() }.
   A page is only drawn when its picture scrolls near the screen, so a very long PDF stays quick. */
(function () {
  "use strict";

  window.PdfSplitPreview = function (box, loadPdfJs, PDFJS) {
    var docBytes = null, docPromise = null;   // the open PDF, kept until another file is shown
    var shown = "";                           // what is on screen, so the same choice is not drawn again
    var watcher = null;
    var queue = Promise.resolve();            // pages are drawn one at a time
    var version = 0;                          // goes up when the list changes, so old drawing jobs are skipped

    function el(tag, className, text) {
      var node = document.createElement(tag);
      node.className = className;
      if (text) node.textContent = text;
      return node;
    }

    function openDoc(bytes) {
      if (bytes !== docBytes) {
        if (docPromise) docPromise.then(function (doc) { doc.loadingTask.destroy(); }, function () {});
        docBytes = bytes;
        docPromise = loadPdfJs().then(function (lib) {
          return lib.getDocument({ data: bytes.slice(0), cMapUrl: PDFJS + "cmaps/", cMapPacked: true,
                                   standardFontDataUrl: PDFJS + "standard_fonts/" }).promise;
        });
      }
      return docPromise;
    }

    // Draws page n so that its longest side is `size` screen pixels. Resolves to a canvas.
    function draw(bytes, n, size) {
      return openDoc(bytes).then(function (doc) {
        return doc.getPage(n);
      }).then(function (page) {
        var base = page.getViewport({ scale: 1 });
        var fit = size / Math.max(base.width, base.height);
        var vp = page.getViewport({ scale: fit * Math.min(window.devicePixelRatio || 1, 2) });
        var canvas = document.createElement("canvas");
        canvas.width = Math.floor(vp.width);
        canvas.height = Math.floor(vp.height);
        return page.render({ canvas: canvas, canvasContext: canvas.getContext("2d"), viewport: vp }).promise.then(function () {
          return canvas;
        });
      });
    }

    function enlarge(bytes, n) {
      var dialog = el("dialog", "pdf-preview-big");
      var close = el("button", "pdf-small", "Close");
      close.type = "button";
      dialog.setAttribute("aria-label", "Page " + n);
      dialog.appendChild(close);
      document.body.appendChild(dialog);
      close.addEventListener("click", function () { dialog.close(); });
      dialog.addEventListener("click", function (e) { if (e.target === dialog) dialog.close(); });   // a press outside closes it
      dialog.addEventListener("close", function () { dialog.remove(); });
      dialog.showModal();
      draw(bytes, n, 1000).then(function (canvas) {
        canvas.setAttribute("role", "img");
        canvas.setAttribute("aria-label", "Picture of page " + n);
        dialog.appendChild(canvas);
      }).catch(function () {
        dialog.appendChild(el("p", "", "This page could not be drawn."));
      });
    }

    function thumb(bytes, n) {
      var button = el("button", "pdf-preview-page");
      button.type = "button";
      button.setAttribute("aria-label", "Page " + n + ": show bigger");
      button.setAttribute("data-page", n);
      button.appendChild(el("span", "pdf-preview-pic"));
      button.appendChild(el("span", "pdf-preview-num", "Page " + n));
      button.addEventListener("click", function () { enlarge(bytes, n); });
      return button;
    }

    function fill(bytes, button, mine) {
      queue = queue.then(function () {
        if (mine !== version) return;
        return draw(bytes, Number(button.getAttribute("data-page")), 160).then(function (canvas) {
          canvas.setAttribute("aria-hidden", "true");
          button.firstChild.appendChild(canvas);
        });
      }).catch(function () { /* the page number still shows, and splitting still works */ });
    }

    function hide() {
      version++;
      shown = "";
      if (watcher) watcher.disconnect();
      box.hidden = true;
      box.textContent = "";
    }

    function show(bytes, jobs) {
      var key = jobs.map(function (j) { return j.name + ":" + j.pages.join(","); }).join("|");
      if (bytes === docBytes && key === shown) return;
      hide();
      shown = key;
      var mine = version;
      var total = jobs.reduce(function (sum, j) { return sum + j.pages.length; }, 0);
      box.appendChild(el("p", "pdf-preview-title", "Preview: " + total + (total === 1 ? " page" : " pages") + " in " +
        jobs.length + (jobs.length === 1 ? " new file" : " new files") + ". Press a page to see it bigger."));
      var scroll = el("div", "pdf-preview-scroll");
      scroll.tabIndex = 0;
      scroll.setAttribute("role", "region");
      scroll.setAttribute("aria-label", "Page preview");
      box.appendChild(scroll);
      box.hidden = false;
      watcher = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          watcher.unobserve(entry.target);
          fill(bytes, entry.target, mine);
        });
      }, { root: scroll, rootMargin: "200px" });
      // One heading and grid for each new file; when every file is a single page, one grid is enough.
      var singles = jobs.length > 1 && jobs.every(function (j) { return j.pages.length === 1; });
      var grid = null;
      jobs.forEach(function (job) {
        if (!grid || !singles) {
          if (jobs.length > 1 && !singles) scroll.appendChild(el("p", "pdf-preview-file", job.name));
          grid = el("div", "pdf-preview-grid");
          scroll.appendChild(grid);
        }
        job.pages.forEach(function (n) {
          var button = thumb(bytes, n);
          grid.appendChild(button);
          watcher.observe(button);
        });
      });
    }

    return { show: show, hide: hide };
  };
})();
