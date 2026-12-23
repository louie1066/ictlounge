/* PDF tools (pages under /tools/). Everything runs in the visitor's browser with the pdf-lib library (js/vendor/pdf-lib.min.js).
   The files are read into memory, changed there and saved as a new download. Nothing is uploaded.
   Each tool box is <div class="pdf-tool" data-tool="NAME" hidden>; this script shows the box and starts the matching tool.
   Tools so far: merge, split. */
(function () {
  "use strict";
  var me = document.currentScript;   // this file's own address, used to find the PDF.js folder
  var boxes = document.querySelectorAll(".pdf-tool");
  if (!boxes.length) return;

  var STARTERS = { merge: startMerge, split: startSplit };
  // Tools in their own file (such as js/pdf-edit.js) load before this script and add their starter to window.PdfToolStarters.
  var EXTRA = window.PdfToolStarters || {};
  Object.keys(EXTRA).forEach(function (name) { STARTERS[name] = EXTRA[name]; });

  function isPdf(file) {
    return file.type === "application/pdf" || /\.pdf$/i.test(file.name);
  }

  // Reads a file into memory. onProgress(bytesRead) is called while it reads (this is real progress, not a pretend bar).
  function readBytes(file, onProgress) {
    return new Promise(function (resolve, reject) {
      var reader = new FileReader();
      reader.onprogress = function (e) { if (onProgress && e.lengthComputable) onProgress(e.loaded); };
      reader.onload = function () { resolve(reader.result); };
      reader.onerror = function () { reject(reader.error); };
      reader.readAsArrayBuffer(file);
    });
  }

  function wait(ms) {
    return new Promise(function (resolve) { setTimeout(resolve, Math.max(0, ms)); });
  }

  // The animated progress panel in a tool box (<div data-progress>). kind picks the picture: load, merge or split.
  // Small files finish in a blink, so each stage stays on screen for at least a moment (see MIN_SHOW) to be seen.
  var MIN_SHOW = 1700;
  function makeProgress(box) {
    var wrap = box.querySelector("[data-progress]");
    var track = wrap && wrap.querySelector(".pdf-bar");
    var bar = wrap && wrap.querySelector("[data-bar]");
    var text = wrap && wrap.querySelector("[data-progress-text]");
    return {
      show: function (kind, label) {
        if (!wrap) return;
        wrap.setAttribute("data-kind", kind);
        wrap.hidden = false;
        // The panel sits under the drop box, where the options or file list are hidden while it runs. If it is still partly off
        // screen (a short window), scroll it into view.
        var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
        if (wrap.scrollIntoView) wrap.scrollIntoView({ block: "nearest", behavior: still ? "auto" : "smooth" });
        bar.style.transition = "none";   // start from empty without the bar sliding back
        bar.style.width = "0%";
        void bar.offsetWidth;
        bar.style.transition = "";
        this.set(0, label);
      },
      // The work is often finished in a blink. Fill the rest of the bar over the time left up to MIN_SHOW, so the
      // stage can be seen, then report "Done". Returns a promise that resolves when that time is up.
      finish: function (started) {
        var remaining = Math.max(0, MIN_SHOW - (Date.now() - started));
        if (wrap) {
          bar.style.transitionDuration = remaining + "ms";
          this.set(1, "Finishing\u2026");
        }
        return wait(remaining).then(function () {
          if (wrap) { bar.style.transitionDuration = ""; text.textContent = "Done"; }
        });
      },
      set: function (fraction, label) {
        if (!wrap) return;
        var pct = Math.round(Math.max(0, Math.min(1, fraction)) * 100);
        bar.style.width = pct + "%";
        track.setAttribute("aria-valuenow", String(pct));
        if (label) text.textContent = label;
      },
      hide: function () { if (wrap) wrap.hidden = true; }
    };
  }

  function formatSize(bytes) {
    if (bytes < 1024) return bytes + " bytes";
    if (bytes < 1024 * 1024) return Math.round(bytes / 1024) + " KB";
    return (bytes / (1024 * 1024)).toFixed(1) + " MB";
  }

  function plural(n, word) {
    return n + " " + word + (n === 1 ? "" : "s");
  }

  // ---------- first-page pictures for the Merge list ----------
  // PDF.js (the copy in js/vendor/, as js/pdf-pages.js uses) draws the first page of each file as a small picture.
  // If it cannot, the list shows a plain "PDF" box instead, and merging still works.
  var THUMB = 160;   // longest side of a picture, in CSS pixels
  var PDFJS = new URL("vendor/pdfjs-6.5.438/", me ? me.src : location.href).href;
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
  // Resolves to a PNG address (data URL) of the first page, or "" if it cannot be drawn. Never rejects.
  function makeThumb(bytes) {
    return loadPdfJs().then(function (lib) {
      return lib.getDocument({ data: bytes.slice(0), cMapUrl: PDFJS + "cmaps/", cMapPacked: true, standardFontDataUrl: PDFJS + "standard_fonts/" }).promise.then(function (doc) {
        return doc.getPage(1).then(function (page) {
          var base = page.getViewport({ scale: 1 });
          var fit = THUMB / Math.max(base.width, base.height);
          var vp = page.getViewport({ scale: fit * Math.min(window.devicePixelRatio || 1, 2) });
          var canvas = document.createElement("canvas");
          canvas.width = Math.floor(vp.width);
          canvas.height = Math.floor(vp.height);
          return page.render({ canvas: canvas, canvasContext: canvas.getContext("2d"), viewport: vp }).promise.then(function () {
            return canvas.toDataURL("image/png");
          });
        }).then(function (url) { doc.loadingTask.destroy(); return url; }, function (err) { doc.loadingTask.destroy(); throw err; });
      });
    }).catch(function () { return ""; });
  }

  // ---------- Merge PDF ----------
  function startMerge(box) {
    var input = box.querySelector("[data-input]");
    var pick = box.querySelector("[data-pick]");
    var drop = box.querySelector("[data-drop]");
    var list = box.querySelector("[data-list]");
    var summary = box.querySelector("[data-summary]");
    var run = box.querySelector("[data-run]");
    var clear = box.querySelector("[data-clear]");
    var status = box.querySelector("[data-status]");
    var result = box.querySelector("[data-result]");
    var link = box.querySelector("[data-download]");
    var progress = makeProgress(box);
    var files = [];      // { id, name, size, bytes, pages, thumb }
    var nextId = 1;
    var busy = false;
    var downloadUrl = null;

    function hideResult() {
      result.hidden = true;
      if (downloadUrl) { URL.revokeObjectURL(downloadUrl); downloadUrl = null; }
    }

    function render(focusId, focusAct) {
      list.textContent = "";
      files.forEach(function (f, i) {
        var li = document.createElement("li");
        li.setAttribute("data-file-id", f.id);
        // The picture of the first page. Press and hold it (touch) or drag it (mouse) to move the file; see startDrag.
        var thumb = document.createElement("span");
        thumb.className = "pdf-file-thumb";
        thumb.setAttribute("aria-hidden", "true");
        if (f.thumb) { var img = document.createElement("img"); img.src = f.thumb; img.alt = ""; img.draggable = false; thumb.appendChild(img); }
        else { thumb.classList.add("is-empty"); thumb.textContent = "PDF"; }
        thumb.addEventListener("pointerdown", startDrag.bind(null, f.id));
        var name = document.createElement("span");
        name.className = "pdf-file-name";
        name.textContent = f.name;
        var meta = document.createElement("span");
        meta.className = "pdf-file-meta";
        meta.textContent = plural(f.pages, "page") + ", " + formatSize(f.size);
        var actions = document.createElement("span");
        actions.className = "pdf-file-actions";
        [["up", "↑", "Move up", i === 0], ["down", "↓", "Move down", i === files.length - 1],
         ["remove", "Remove", "Remove", false]].forEach(function (a) {
          var b = document.createElement("button");
          b.type = "button";
          b.className = "pdf-small";
          b.textContent = a[1];
          b.setAttribute("aria-label", a[2] + ": " + f.name);
          b.disabled = a[3] || busy;
          b.setAttribute("data-id", f.id);
          b.setAttribute("data-act", a[0]);
          actions.appendChild(b);
        });
        li.appendChild(thumb); li.appendChild(name); li.appendChild(meta); li.appendChild(actions);
        list.appendChild(li);
      });
      var total = files.reduce(function (sum, f) { return sum + f.pages; }, 0);
      summary.textContent = files.length ? plural(files.length, "file") + ", " + plural(total, "page") + " in total." : "";
      list.hidden = busy;      // the animation takes the list's place while a stage runs
      summary.hidden = busy;
      run.disabled = busy || files.length < 2;
      clear.hidden = !files.length;
      clear.disabled = busy;
      if (focusId) {
        var target = list.querySelector('[data-id="' + focusId + '"][data-act="' + focusAct + '"]');
        if (target && !target.disabled) target.focus();
        else {
          var fallback = list.querySelector('[data-id="' + focusId + '"]:not(:disabled)');
          if (fallback) fallback.focus();
        }
      }
    }

    function addFiles(fileList) {
      var chosen = Array.prototype.slice.call(fileList);
      var pdfs = chosen.filter(isPdf);
      var problems = [];
      if (pdfs.length < chosen.length) problems.push(plural(chosen.length - pdfs.length, "file") + " skipped because it is not a PDF.");
      hideResult();
      if (!pdfs.length) { status.textContent = problems.join(" "); return; }
      status.textContent = "Reading files…";
      busy = true;
      render();
      var started = Date.now();
      var total = pdfs.reduce(function (sum, f) { return sum + f.size; }, 0) || 1;
      var done = 0;
      progress.show("load", "Loading into your browser…");
      var chain = Promise.resolve();
      pdfs.forEach(function (file, n) {
        chain = chain.then(function () {
          progress.set(done / total, "Loading file " + (n + 1) + " of " + pdfs.length + ": " + file.name);
          return readBytes(file, function (loaded) { progress.set((done + loaded) / total); }).then(function (bytes) {
            return PDFLib.PDFDocument.load(bytes).then(function (doc) {
              var pages = doc.getPageCount();
              return makeThumb(bytes).then(function (thumb) {
                files.push({ id: nextId++, name: file.name, size: file.size, bytes: bytes, pages: pages, thumb: thumb });
              });
            });
          }).then(function () {
            done += file.size;
            progress.set(done / total);
          }).catch(function (err) {
            var locked = err && /encrypt/i.test(String(err.name || "") + " " + String(err.message || ""));
            problems.push(file.name + (locked ? " is protected with a password, so it cannot be merged." : " could not be read as a PDF."));
          });
        });
      });
      chain.then(function () {
        return progress.finish(started);
      }).then(function () {
        progress.hide();
        busy = false;
        status.textContent = problems.join(" ");
        render();
      });
    }

    function merge() {
      if (busy || files.length < 2) return;
      busy = true;
      hideResult();
      render();
      status.textContent = "Merging…";
      var started = Date.now();
      progress.show("merge", "Joining your files…");
      var out;
      var step = Promise.resolve();
      step = step.then(function () { return PDFLib.PDFDocument.create(); }).then(function (doc) { out = doc; });
      files.forEach(function (f, i) {
        step = step.then(function () {
          status.textContent = "Adding file " + (i + 1) + " of " + files.length + "…";
          progress.set(i / (files.length + 1), "Adding file " + (i + 1) + " of " + files.length + "…");
          return PDFLib.PDFDocument.load(f.bytes);
        }).then(function (src) {
          return out.copyPages(src, src.getPageIndices());
        }).then(function (pages) {
          pages.forEach(function (p) { out.addPage(p); });
        });
      });
      step.then(function () {
        progress.set(files.length / (files.length + 1), "Saving the new PDF…");
        return out.save();
      }).then(function (bytes) {
        return progress.finish(started).then(function () { return bytes; });
      }).then(function (bytes) {
        progress.hide();
        downloadUrl = URL.createObjectURL(new Blob([bytes], { type: "application/pdf" }));
        link.href = downloadUrl;
        status.textContent = "Done. Your merged PDF has " + plural(out.getPageCount(), "page") + " (" + formatSize(bytes.length) + ").";
        result.hidden = false;
        busy = false;
        render();
        link.focus();
      }).catch(function () {
        progress.hide();
        busy = false;
        status.textContent = "Something went wrong while merging. Check that each file opens in a PDF viewer, then try again.";
        render();
      });
    }

    // Reordering by dragging a file's picture. A mouse or pen drags at once. On a touch screen, press and hold the picture for
    // a moment (the file lifts and the phone buzzes), then drag; a quick swipe still scrolls the page. The arrow buttons still work.
    // The listeners sit on the document, because moving a row in the list makes the browser let go of the pointer.
    var drag = null;
    function blockScroll(e) { if (drag && drag.moved && e.cancelable) e.preventDefault(); }
    function blockMenu(e) { if (drag) e.preventDefault(); }
    function liftRow() {
      var d = drag;
      if (!d || d.moved) return;
      d.moved = true;
      d.row.classList.add("is-dragging");
      document.body.classList.add("pdf-dragging");
      if (navigator.vibrate) { try { navigator.vibrate(15); } catch (err) { /* not allowed: carry on */ } }
      requestDragFrame();
    }
    function startDrag(id, e) {
      if (busy || (e.pointerType === "mouse" && e.button !== 0)) return;
      var row = e.currentTarget.parentNode;   // the list item that holds this picture
      var r = row.getBoundingClientRect();
      drag = { id: id, row: row, moved: false, x: e.clientX, y: e.clientY, px: e.clientX, py: e.clientY,
               offY: e.clientY - r.top, frame: 0, timer: 0, touch: e.pointerType === "touch" };
      document.addEventListener("pointermove", dragMove);
      document.addEventListener("pointerup", dragEnd);
      document.addEventListener("pointercancel", dragEnd);
      if (drag.touch) {
        drag.timer = setTimeout(liftRow, 350);   // held still long enough: pick the file up
        document.addEventListener("touchmove", blockScroll, { passive: false });
        document.addEventListener("contextmenu", blockMenu);
        return;   // no preventDefault here, so a quick swipe can still scroll
      }
      e.preventDefault();   // mouse: stop text selection while dragging
    }
    function requestDragFrame() { if (drag && !drag.frame) drag.frame = requestAnimationFrame(dragFrame); }
    function dragMove(e) {
      var d = drag;
      if (!d) return;
      d.px = e.clientX; d.py = e.clientY;
      if (!d.moved) {
        var dist = Math.abs(d.px - d.x) + Math.abs(d.py - d.y);
        if (d.touch) { if (dist > 12) dragEnd(); return; }   // moved before the hold finished: the visitor is scrolling
        if (dist < 6) return;                                 // still a click
        liftRow();
        return;
      }
      requestDragFrame();
    }
    // Once per screen frame: scroll if the pointer is near the top or bottom edge, move the row past the neighbour under the
    // pointer, and keep the row under the pointer.
    function dragFrame() {
      var d = drag;
      if (!d) return;
      d.frame = 0;
      var row = d.row, speed = 0, edge = 90, vh = window.innerHeight;
      if (d.py < edge) speed = -Math.ceil((edge - Math.max(d.py, 0)) / edge * 22);
      else if (d.py > vh - edge) speed = Math.ceil((Math.min(d.py, vh) - (vh - edge)) / edge * 22);
      if (speed) window.scrollBy(0, speed);
      var el = document.elementFromPoint(d.px, d.py), target = el && el.closest && el.closest(".pdf-files li");
      if (target && target !== row && target.parentNode === list) {
        var r = target.getBoundingClientRect();
        if (d.py < r.top + r.height / 2) { if (row.nextElementSibling !== target) list.insertBefore(row, target); }   // upper half: before it
        else if (row.previousElementSibling !== target) list.insertBefore(row, target.nextElementSibling);            // lower half: after it
      }
      row.style.transform = "";   // read where the row's place is in the list, then lay it over the pointer
      var home = row.getBoundingClientRect();
      row.style.transform = "translateY(" + (d.py - d.offY - home.top) + "px)";
      if (speed) requestDragFrame();   // keep scrolling while the pointer rests near the edge
    }
    function dragEnd() {
      var d = drag;
      drag = null;
      if (!d) return;
      document.removeEventListener("pointermove", dragMove);
      document.removeEventListener("pointerup", dragEnd);
      document.removeEventListener("pointercancel", dragEnd);
      document.removeEventListener("touchmove", blockScroll);
      document.removeEventListener("contextmenu", blockMenu);
      clearTimeout(d.timer);
      if (d.frame) cancelAnimationFrame(d.frame);
      document.body.classList.remove("pdf-dragging");
      if (!d.moved) return;
      // The rows are now in their new order on screen. Copy that order to the list of files, then draw the list again.
      var order = Array.prototype.map.call(list.children, function (li) { return Number(li.getAttribute("data-file-id")); });
      files.sort(function (a, b) { return order.indexOf(a.id) - order.indexOf(b.id); });
      hideResult();
      status.textContent = "";
      render();
    }

    pick.addEventListener("click", function () { input.click(); });
    input.addEventListener("change", function () {
      if (input.files && input.files.length) addFiles(input.files);
      input.value = "";   // lets the same file be chosen again
    });
    ["dragenter", "dragover"].forEach(function (name) {
      drop.addEventListener(name, function (e) { e.preventDefault(); drop.classList.add("is-over"); });
    });
    ["dragleave", "drop"].forEach(function (name) {
      drop.addEventListener(name, function (e) { e.preventDefault(); drop.classList.remove("is-over"); });
    });
    drop.addEventListener("drop", function (e) {
      if (e.dataTransfer && e.dataTransfer.files.length) addFiles(e.dataTransfer.files);
    });
    list.addEventListener("click", function (e) {
      var b = e.target.closest("button[data-act]");
      if (!b || busy) return;
      var id = Number(b.getAttribute("data-id"));
      var act = b.getAttribute("data-act");
      var i = files.map(function (f) { return f.id; }).indexOf(id);
      if (i < 0) return;
      hideResult();
      status.textContent = "";
      if (act === "remove") {
        files.splice(i, 1);
        render();
        var next = files[i] || files[i - 1];
        if (next) render(next.id, "remove"); else pick.focus();
        return;
      }
      var j = act === "up" ? i - 1 : i + 1;
      if (j < 0 || j >= files.length) return;
      var moved = files.splice(i, 1)[0];
      files.splice(j, 0, moved);
      render(id, act);
    });
    clear.addEventListener("click", function () {
      if (busy) return;
      files = [];
      hideResult();
      status.textContent = "";
      render();
      pick.focus();
    });
    run.addEventListener("click", merge);
    render();
  }

  // ---------- ZIP file (no compression) ----------
  // A ZIP made of the files exactly as they are: enough to bundle several small PDFs into one download.
  var CRC_TABLE = (function () {
    var table = [];
    for (var n = 0; n < 256; n++) {
      var c = n;
      for (var k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
      table[n] = c >>> 0;
    }
    return table;
  })();

  function crc32(bytes) {
    var crc = 0xffffffff;
    for (var i = 0; i < bytes.length; i++) crc = CRC_TABLE[(crc ^ bytes[i]) & 0xff] ^ (crc >>> 8);
    return (crc ^ 0xffffffff) >>> 0;
  }

  // entries: [{ name, bytes (Uint8Array) }]. Returns a Uint8Array holding the ZIP file.
  function makeZip(entries) {
    var encoder = new TextEncoder();
    var now = new Date();
    var time = (now.getHours() << 11) | (now.getMinutes() << 5) | (now.getSeconds() >> 1);
    var date = ((now.getFullYear() - 1980) << 9) | ((now.getMonth() + 1) << 5) | now.getDate();
    var parts = [], central = [], offset = 0;

    function u16(v) { return [v & 255, (v >>> 8) & 255]; }
    function u32(v) { return [v & 255, (v >>> 8) & 255, (v >>> 16) & 255, (v >>> 24) & 255]; }

    entries.forEach(function (entry) {
      var name = encoder.encode(entry.name);
      var crc = crc32(entry.bytes);
      var size = entry.bytes.length;
      // bit 11 of the flags says the file name is UTF-8
      var local = [0x50, 0x4b, 3, 4].concat(u16(20), u16(0x0800), u16(0), u16(time), u16(date), u32(crc), u32(size), u32(size),
        u16(name.length), u16(0));
      parts.push(new Uint8Array(local), name, entry.bytes);
      central.push(new Uint8Array([0x50, 0x4b, 1, 2].concat(u16(20), u16(20), u16(0x0800), u16(0), u16(time), u16(date), u32(crc),
        u32(size), u32(size), u16(name.length), u16(0), u16(0), u16(0), u16(0), u32(0), u32(offset))), name);
      offset += local.length + name.length + size;
    });
    var centralSize = central.reduce(function (sum, p) { return sum + p.length; }, 0);
    var end = new Uint8Array([0x50, 0x4b, 5, 6].concat(u16(0), u16(0), u16(entries.length), u16(entries.length),
      u32(centralSize), u32(offset), u16(0)));
    var all = parts.concat(central, [end]);
    var out = new Uint8Array(all.reduce(function (sum, p) { return sum + p.length; }, 0));
    var at = 0;
    all.forEach(function (p) { out.set(p, at); at += p.length; });
    return out;
  }

  // ---------- Split PDF ----------
  // Turns "1-3, 5, 8-" into [[1, 3], [5, 5], [8, lastPage]]. Returns { error } when the text cannot be used.
  function parseRanges(text, lastPage) {
    var pieces = text.split(",").map(function (s) { return s.trim(); }).filter(Boolean);
    if (!pieces.length) return { error: "Type the pages you want, for example 1-3, 5." };
    var ranges = [];
    for (var i = 0; i < pieces.length; i++) {
      var m = /^(\d+)\s*(?:(-)\s*(\d*))?$/.exec(pieces[i]);
      if (!m) return { error: "\u201c" + pieces[i] + "\u201d is not a page or a range. Use numbers like 3 or 1-3." };
      var from = Number(m[1]);
      var to = m[2] ? (m[3] ? Number(m[3]) : lastPage) : from;
      if (from < 1 || to < 1) return { error: "Page numbers start at 1." };
      if (from > lastPage || to > lastPage) return { error: "This file has " + plural(lastPage, "page") + ", so \u201c" + pieces[i] + "\u201d is too high." };
      if (to < from) return { error: "\u201c" + pieces[i] + "\u201d goes backwards. Write the smaller page number first." };
      ranges.push([from, to]);
    }
    return { ranges: ranges };
  }

  function startSplit(box) {
    var input = box.querySelector("[data-input]");
    var pick = box.querySelector("[data-pick]");
    var drop = box.querySelector("[data-drop]");
    var summary = box.querySelector("[data-summary]");
    var options = box.querySelector("[data-options]");
    var rangesBox = box.querySelector("[data-ranges-box]");
    var rangesInput = box.querySelector("[data-ranges]");
    var run = box.querySelector("[data-run]");
    var clear = box.querySelector("[data-clear]");
    var status = box.querySelector("[data-status]");
    var result = box.querySelector("[data-result]");
    var link = box.querySelector("[data-download]");
    var progress = makeProgress(box);
    var current = null;   // { name, bytes, pages }
    var busy = false;
    var downloadUrl = null;
    // Pictures of the chosen pages (js/pdf-split-preview.js). Splitting still works if that script did not load.
    var preview = window.PdfSplitPreview ? window.PdfSplitPreview(box.querySelector("[data-preview]"), loadPdfJs, PDFJS) : null;
    var previewTimer = 0;

    // The new files the choices would make: [{ name, pages: [1-based page numbers] }]. { error } if the ranges cannot be used.
    function plan() {
      var base = current.name.replace(/\.pdf$/i, "");
      var kind = mode();
      if (kind === "every") {
        return { jobs: range(1, current.pages).map(function (n) { return { name: base + "-page-" + n + ".pdf", pages: [n] }; }) };
      }
      var parsed = parseRanges(rangesInput.value, current.pages);
      if (parsed.error) return parsed;
      if (kind === "extract") {
        var all = [];
        parsed.ranges.forEach(function (r) { all = all.concat(range(r[0], r[1])); });
        return { jobs: [{ name: base + "-pages.pdf", pages: all }] };
      }
      return { jobs: parsed.ranges.map(function (r) {
        return { name: base + "-pages-" + (r[0] === r[1] ? r[0] : r[0] + "-" + r[1]) + ".pdf", pages: range(r[0], r[1]) };
      }) };
    }

    function updatePreview() {
      clearTimeout(previewTimer);
      if (!preview) return;
      if (!current || busy) { preview.hide(); return; }
      var p = plan();
      if (p.error) preview.hide(); else preview.show(current.bytes, p.jobs);
    }

    function mode() {
      return box.querySelector('input[name="split-mode"]:checked').value;
    }

    function hideResult() {
      result.hidden = true;
      if (downloadUrl) { URL.revokeObjectURL(downloadUrl); downloadUrl = null; }
    }

    function refresh() {
      options.hidden = !current || busy;   // the animation takes the options' place while a stage runs
      clear.hidden = !current;
      rangesBox.hidden = mode() === "every";
      run.disabled = busy || !current;
      clear.disabled = busy;
      summary.textContent = current ? current.name + ": " + plural(current.pages, "page") + ", " + formatSize(current.size) + "." : "";
      updatePreview();
    }

    function loadFile(file) {
      if (!isPdf(file)) { status.textContent = file.name + " is not a PDF."; return; }
      hideResult();
      status.textContent = "Reading file\u2026";
      var started = Date.now();
      busy = true;
      refresh();
      progress.show("load", "Loading " + file.name + " into your browser\u2026");
      readBytes(file, function (loaded) { progress.set(loaded / (file.size || 1)); }).then(function (bytes) {
        return PDFLib.PDFDocument.load(bytes).then(function (doc) {
          return progress.finish(started).then(function () {
            progress.hide();
            busy = false;
            current = { name: file.name, size: file.size, bytes: bytes, pages: doc.getPageCount() };
            status.textContent = "";
            refresh();
            if (mode() !== "every") rangesInput.focus(); else run.focus();
          });
        });
      }).catch(function (err) {
        progress.hide();
        busy = false;
        refresh();
        var locked = err && /encrypt/i.test(String(err.name || "") + " " + String(err.message || ""));
        status.textContent = file.name + (locked ? " is protected with a password, so it cannot be split." : " could not be read as a PDF.");
      });
    }

    // Builds one PDF from the 1-based page numbers in list.
    function build(src, list) {
      return PDFLib.PDFDocument.create().then(function (out) {
        return out.copyPages(src, list.map(function (n) { return n - 1; })).then(function (pages) {
          pages.forEach(function (p) { out.addPage(p); });
          return out.save();
        });
      });
    }

    function range(from, to) {
      var list = [];
      for (var n = from; n <= to; n++) list.push(n);
      return list;
    }

    function finish(blob, filename, message) {
      downloadUrl = URL.createObjectURL(blob);
      link.href = downloadUrl;
      link.setAttribute("download", filename);
      link.textContent = "Download " + filename;
      status.textContent = message;
      result.hidden = false;
      busy = false;
      refresh();
      link.focus();
    }

    function split() {
      if (busy || !current) return;
      var base = current.name.replace(/\.pdf$/i, "");
      var planned = plan();
      if (planned.error) { status.textContent = planned.error; rangesInput.focus(); return; }
      busy = true;
      hideResult();
      refresh();
      status.textContent = "Splitting\u2026";
      var started = Date.now();
      progress.show("split", "Splitting your PDF\u2026");
      var src;
      var jobs = planned.jobs;
      var files = [];
      var step = PDFLib.PDFDocument.load(current.bytes).then(function (doc) { src = doc; });
      jobs.forEach(function (job, i) {
        step = step.then(function () {
          if (jobs.length > 1) status.textContent = "Making file " + (i + 1) + " of " + jobs.length + "\u2026";
          progress.set(i / jobs.length, jobs.length > 1 ? "Making file " + (i + 1) + " of " + jobs.length + "\u2026" : "Making your new PDF\u2026");
          return build(src, job.pages);
        }).then(function (bytes) {
          files.push({ name: job.name, bytes: bytes });
        });
      });
      step.then(function () {
        return progress.finish(started);
      }).then(function () {
        progress.hide();
        if (files.length === 1) {
          finish(new Blob([files[0].bytes], { type: "application/pdf" }), files[0].name,
            "Done. Your new PDF has " + plural(jobs[0].pages.length, "page") + " (" + formatSize(files[0].bytes.length) + ").");
        } else {
          var zip = makeZip(files);
          finish(new Blob([zip], { type: "application/zip" }), base + "-split.zip",
            "Done. Your ZIP file holds " + plural(files.length, "PDF file") + " (" + formatSize(zip.length) + ").");
        }
      }).catch(function () {
        progress.hide();
        busy = false;
        status.textContent = "Something went wrong while splitting. Check that the file opens in a PDF viewer, then try again.";
        refresh();
      });
    }

    pick.addEventListener("click", function () { input.click(); });
    input.addEventListener("change", function () {
      if (input.files && input.files.length) loadFile(input.files[0]);
      input.value = "";
    });
    ["dragenter", "dragover"].forEach(function (name) {
      drop.addEventListener(name, function (e) { e.preventDefault(); drop.classList.add("is-over"); });
    });
    ["dragleave", "drop"].forEach(function (name) {
      drop.addEventListener(name, function (e) { e.preventDefault(); drop.classList.remove("is-over"); });
    });
    drop.addEventListener("drop", function (e) {
      if (e.dataTransfer && e.dataTransfer.files.length) loadFile(e.dataTransfer.files[0]);
    });
    Array.prototype.forEach.call(box.querySelectorAll('input[name="split-mode"]'), function (radio) {
      radio.addEventListener("change", function () { hideResult(); status.textContent = ""; refresh(); });
    });
    rangesInput.addEventListener("input", function () {
      hideResult();
      status.textContent = "";
      clearTimeout(previewTimer);
      previewTimer = setTimeout(updatePreview, 400);   // wait for a pause in typing
    });
    rangesInput.addEventListener("keydown", function (e) {
      if (e.key === "Enter") { e.preventDefault(); split(); }
    });
    clear.addEventListener("click", function () {
      if (busy) return;
      current = null;
      hideResult();
      status.textContent = "";
      refresh();
      pick.focus();
    });
    run.addEventListener("click", split);
    refresh();
  }

  // ---------- Start ----------
  Array.prototype.forEach.call(boxes, function (box) {
    var start = STARTERS[box.getAttribute("data-tool")];
    if (!start) return;
    if (!window.PDFLib) {
      box.hidden = false;
      box.textContent = "The PDF library could not be loaded. Check your connection and reload the page.";
      return;
    }
    box.hidden = false;
    // The shared helpers are passed on, so a tool in its own file can use the same progress panel and file reading.
    start(box, { makeProgress: makeProgress, readBytes: readBytes, isPdf: isPdf, formatSize: formatSize, plural: plural, wait: wait,
                 makeZip: makeZip, parseRanges: parseRanges });
  });
})();
