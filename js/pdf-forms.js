/* Fill in PDF Forms (tools/fill-forms.html). The visitor chooses a PDF form. Each page is drawn as a preview with real boxes laid over the
   fillable fields (PDF.js gives where the fields are, pdf-lib gives their types, values and options). Save the filled form writes the
   answers into the fields and gives a new PDF to download. Everything runs in the browser. Nothing is uploaded.

   - The answers live in one object (fields[name].value), not in the boxes, so they are kept when the visitor moves to another page.
     A field that appears in several places (same name) shows the same answer everywhere.
   - Only fields whose answer changed are written. "Make the answers permanent" then flattens the form (the boxes become page content).
   - Answers are drawn by pdf-lib with Helvetica, so a character outside that font is refused as it is typed (the box turns red).
   - A form that also holds an XFA copy has that copy removed when saving, because programs would show it instead of the answers.
   - Signature fields and buttons are left alone.

   Registers the "forms" starter in window.PdfToolStarters; js/pdf-tools.js (loaded after this file) starts it. */
(function () {
  "use strict";
  var me = document.currentScript;
  var PDFJS = new URL("vendor/pdfjs-6.5.438/", me ? me.src : location.href).href;   // folder of the PDF.js files
  var WIDTH_MAX = 720, WIDTH_MIN = 260;    // the page width at "Fit the width", in CSS pixels
  var PIXEL_LIMIT = 14e6;                  // most canvas pixels drawn for one page (keeps phones from running out of memory)

  window.PdfToolStarters = window.PdfToolStarters || {};
  window.PdfToolStarters.forms = start;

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

  // "form1[0].Name[0]" -> "Name": a short readable label for a box that has no description of its own
  function shortName(name) {
    var last = String(name).split(".").pop().replace(/\[\d+\]$/, "").replace(/[_]+/g, " ").trim();
    return last || String(name);
  }
  function amount(n, one, many) { return n + " " + (n === 1 ? one : many); }
  function sameValue(a, b) { return JSON.stringify(a) === JSON.stringify(b); }
  function copyValue(v) { return Array.isArray(v) ? v.slice() : v; }

  function start(box, h) {
    var $ = function (sel) { return box.querySelector(sel); };
    var input = $("[data-input]"), pick = $("[data-pick]"), drop = $("[data-drop]");
    var editor = $("[data-editor]"), summary = $("[data-summary]");
    var scroller = $("[data-scroll]"), sheet = $("[data-sheet]"), canvas = $("[data-canvas]"), layer = $("[data-fields]"), previewNote = $("[data-preview-note]");
    var showInput = $("[data-show]"), prevBtn = $("[data-prev]"), nextBtn = $("[data-next]"), zoomSel = $("[data-zoom]");
    var flatten = $("[data-flatten]"), undo = $("[data-undo]"), empty = $("[data-empty]");
    var run = $("[data-run]"), clear = $("[data-clear]"), status = $("[data-status]");
    var result = $("[data-result]"), link = $("[data-download]");
    var progress = h.makeProgress(box);

    var fileName = "", fileSize = 0, pdfBytes = null, pdfDoc = null, pageCount = 0;
    var fields = {};          // name -> {name, type, label, value, original, options, multi, multiline, maxLen, readOnly}
    var widgets = [];         // one per box on a page: {name, page, rect, option, size, label}
    var fieldPages = [];      // the pages that hold at least one fillable box
    var ignored = 0;          // signature fields and buttons
    var charSet = null;       // the characters Helvetica can show
    var bad = {};             // names of fields whose answer holds a character that cannot be saved
    var busy = false, downloadUrl = null, renderToken = 0, drawn = null, resizeTimer = 0;
    var reduceMotion = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);

    function hideResult() {
      result.hidden = true;
      if (downloadUrl) { URL.revokeObjectURL(downloadUrl); downloadUrl = null; }
    }
    function names() { return Object.keys(fields); }
    function changedNames() { return names().filter(function (n) { return !sameValue(fields[n].value, fields[n].original); }); }
    function badNames() { return Object.keys(bad); }

    function refresh() {
      var changed = changedNames().length, wrong = badNames();
      var count = names().length;
      summary.textContent = fileName + ": " + h.plural(pageCount, "page") + ", " + amount(count, "fillable box", "fillable boxes") + " on " +
        (fieldPages.length === 1 ? "page " + fieldPages[0] : "pages " + fieldPages.join(", ")) + ". " +
        (changed ? "You have changed " + amount(changed, "answer", "answers") + "." : "Fill in the boxes to save a new file.");
      if (wrong.length) status.textContent = "The answer in “" + fields[wrong[0]].label + "” has a character that cannot be saved in a PDF. Use letters, numbers and common marks.";
      else if (status.getAttribute("data-bad")) { status.textContent = ""; }
      status.setAttribute("data-bad", wrong.length ? "1" : "");
      run.disabled = busy || !pdfBytes || wrong.length > 0 || (!changed && !flatten.checked);
      undo.disabled = !changed;
      var pages = pageCount;
      prevBtn.disabled = shownPage() <= 1;
      nextBtn.disabled = shownPage() >= pages;
    }

    // ---------- the answers ----------
    function check(name) {   // refuse characters the saved file could not show
      var f = fields[name];
      delete bad[name];
      if (!charSet || (f.type !== "text")) return;
      var text = String(f.value);
      for (var i = 0; i < text.length;) {
        var cp = text.codePointAt(i);
        i += cp > 0xffff ? 2 : 1;
        if (cp === 10 || cp === 13 || cp === 9) continue;
        if (!charSet[cp]) { bad[name] = true; return; }
      }
    }
    function showValue(name, except) {   // put the answer into every box of that field on the page now shown
      var f = fields[name];
      Array.prototype.forEach.call(layer.querySelectorAll('[data-name]'), function (el) {
        if (el === except || el.getAttribute("data-name") !== name) return;
        if (f.type === "check") el.checked = !!f.value;
        else if (f.type === "radio") el.checked = el.value === f.value;
        else if (f.type === "list") Array.prototype.forEach.call(el.options, function (o) { o.selected = f.value.indexOf(o.value) !== -1; });
        else el.value = f.value;
      });
    }
    function setValue(name, value, source) {
      fields[name].value = value;
      check(name);
      if (source) source.setAttribute("aria-invalid", bad[name] ? "true" : "false");
      showValue(name, source);
      hideResult();
      refresh();
    }

    // ---------- drawing a page and the boxes over it ----------
    function shownPage() {
      var n = Math.round(Number(showInput.value));
      if (!isFinite(n) || n < 1) n = 1;
      return Math.min(n, pageCount || 1);
    }
    function widthNow() {
      var room = scroller.clientWidth || (box.clientWidth - 24) || WIDTH_MAX;
      return Math.max(WIDTH_MIN, Math.min(WIDTH_MAX, room - 4)) * Number(zoomSel.value || 1);
    }
    function makeBox(w, vp) {
      var f = fields[w.name], el;
      var label = w.label;
      if (f.type === "text") {
        el = document.createElement(f.multiline ? "textarea" : "input");
        if (!f.multiline) el.type = "text";
        el.value = f.value;
        if (f.maxLen) el.maxLength = f.maxLen;
        el.autocomplete = "off";
        el.spellcheck = false;
        el.addEventListener("input", function () { setValue(w.name, el.value, el); });
      } else if (f.type === "check") {
        el = document.createElement("input");
        el.type = "checkbox";
        el.checked = !!f.value;
        el.addEventListener("change", function () { setValue(w.name, el.checked, el); });
      } else if (f.type === "radio") {
        el = document.createElement("input");
        el.type = "radio";
        el.name = "ff-" + w.name;
        el.value = w.option;
        el.checked = f.value === w.option;
        el.addEventListener("change", function () { if (el.checked) setValue(w.name, w.option, el); });
        label = label + ": " + w.option;
      } else {
        el = document.createElement("select");
        if (f.type === "list") {
          el.multiple = !!f.multi;
          if (!f.multi) el.size = Math.max(2, Math.min(f.options.length + 1, 8));
        } else {
          el.appendChild(new Option("", ""));
        }
        var all = f.options.slice();
        [].concat(f.value).forEach(function (v) { if (v !== "" && all.indexOf(v) === -1) all.push(v); });   // a typed-in answer of an editable list
        all.forEach(function (o) { el.appendChild(new Option(o, o)); });
        if (f.type === "list") Array.prototype.forEach.call(el.options, function (o) { o.selected = f.value.indexOf(o.value) !== -1; });
        else el.value = f.value;
        el.addEventListener("change", function () {
          if (f.type === "list") setValue(w.name, Array.prototype.filter.call(el.options, function (o) { return o.selected; }).map(function (o) { return o.value; }), el);
          else setValue(w.name, el.value, el);
        });
      }
      el.setAttribute("data-name", w.name);
      el.setAttribute("aria-label", label);
      el.title = label;
      el.className = "ff-box ff-" + f.type;
      if (f.readOnly) { el.disabled = true; el.title = label + " (this box cannot be changed)"; }
      if (bad[w.name]) el.setAttribute("aria-invalid", "true");
      var r = w.rect;   // the box as [left, top, right, bottom] in PDF points, turned and moved into the shown page by PDF.js
      var a = vp.convertToViewportPoint(r[0], r[1]), b = vp.convertToViewportPoint(r[2], r[3]);   // two opposite corners
      var x1 = Math.min(a[0], b[0]), x2 = Math.max(a[0], b[0]), y1 = Math.min(a[1], b[1]), y2 = Math.max(a[1], b[1]);
      el.style.left = (100 * x1 / vp.width) + "%";
      el.style.top = (100 * y1 / vp.height) + "%";
      el.style.width = (100 * (x2 - x1) / vp.width) + "%";
      el.style.height = (100 * (y2 - y1) / vp.height) + "%";
      var turn = ((Math.round(vp.rotation) % 360) + 360) % 360;   // a page turned with /Rotate: the typing turns with it
      if (turn && f.type === "text") el.classList.add("ff-turn" + turn);
      if (f.type === "text" || f.type === "drop" || f.type === "list") {
        var px = w.size > 0 ? w.size * vp.scale : (y2 - y1) * (f.multiline ? 0.28 : 0.62);
        el.style.fontSize = Math.max(7, Math.min(px, 24)) + "px";
      }
      return el;
    }

    function renderPage() {
      if (!pdfDoc) return;
      var number = shownPage();
      var width = widthNow();
      if (drawn && drawn.number === number && Math.abs(drawn.width - width) < 2) return;
      var token = ++renderToken;
      previewNote.textContent = "Page " + number + " of " + pageCount + ": " + amount(widgets.filter(function (w) { return w.page === number; }).length, "box", "boxes");
      pdfDoc.getPage(number).then(function (page) {
        if (token !== renderToken) return;
        var base = page.getViewport({ scale: 1 });   // the page as it is shown, so a turned page is turned here too
        var cssW = width, cssH = base.height * width / base.width;
        var ratio = Math.min(window.devicePixelRatio || 1, 2);
        while (ratio > 1 && cssW * cssH * ratio * ratio > PIXEL_LIMIT) ratio -= 0.25;
        ratio = Math.max(1, ratio);
        var vp = page.getViewport({ scale: width / base.width * ratio });
        canvas.width = Math.floor(vp.width);
        canvas.height = Math.floor(vp.height);
        canvas.style.width = cssW + "px";
        canvas.style.height = cssH + "px";
        layer.style.width = cssW + "px";
        layer.style.height = cssH + "px";
        var shownVp = page.getViewport({ scale: width / base.width });   // same page at CSS pixel size, for placing the boxes
        return page.render({ canvas: canvas, canvasContext: canvas.getContext("2d"), viewport: vp }).promise.then(function () {
          if (token !== renderToken) return;
          page.cleanup();
          layer.textContent = "";
          widgets.forEach(function (w) { if (w.page === number) layer.appendChild(makeBox(w, shownVp)); });
          drawn = { number: number, width: width };
          sheet.classList.add("is-ready");
          refresh();
        });
      }).catch(function () {
        if (token === renderToken) { drawn = null; previewNote.textContent = "The page could not be drawn."; }
      });
    }
    function goTo(n) {
      showInput.value = Math.max(1, Math.min(pageCount, n));
      refresh();
      renderPage();
    }
    prevBtn.addEventListener("click", function () { goTo(shownPage() - 1); });
    nextBtn.addEventListener("click", function () { goTo(shownPage() + 1); });
    showInput.addEventListener("change", function () { goTo(shownPage()); });
    zoomSel.addEventListener("change", renderPage);
    window.addEventListener("resize", function () { clearTimeout(resizeTimer); resizeTimer = setTimeout(renderPage, 250); });
    flatten.addEventListener("change", function () { hideResult(); refresh(); });
    undo.addEventListener("click", function () {
      names().forEach(function (n) { fields[n].value = copyValue(fields[n].original); check(n); showValue(n); });
      Array.prototype.forEach.call(layer.querySelectorAll("[aria-invalid]"), function (el) { el.setAttribute("aria-invalid", "false"); });
      hideResult();
      refresh();
    });
    empty.addEventListener("click", function () {
      names().forEach(function (n) {
        var f = fields[n];
        if (f.readOnly) return;
        f.value = f.type === "check" ? false : f.type === "list" ? [] : "";
        check(n);
        showValue(n);
      });
      Array.prototype.forEach.call(layer.querySelectorAll("[aria-invalid]"), function (el) { el.setAttribute("aria-invalid", "false"); });
      hideResult();
      refresh();
    });

    // ---------- reading the fields ----------
    // pdf-lib knows each field's type, answer and choices; PDF.js knows where each box is on its page.
    function describe(form) {
      var out = {}, skipped = 0;
      form.getFields().forEach(function (f) {
        var name = f.getName(), P = PDFLib, item = { name: name, label: shortName(name), readOnly: false };
        try { item.readOnly = !!f.isReadOnly(); } catch (e) { /* keep false */ }
        if (f instanceof P.PDFTextField) {
          item.type = "text";
          item.multiline = !!f.isMultiline();
          item.maxLen = f.getMaxLength() || 0;
          item.value = f.getText() || "";
        } else if (f instanceof P.PDFCheckBox) {
          item.type = "check";
          item.value = !!f.isChecked();
        } else if (f instanceof P.PDFRadioGroup) {
          item.type = "radio";
          item.options = f.getOptions();
          item.value = f.getSelected() || "";
        } else if (f instanceof P.PDFDropdown) {
          item.type = "drop";
          item.options = f.getOptions();
          item.value = (f.getSelected() || [])[0] || "";
        } else if (f instanceof P.PDFOptionList) {
          item.type = "list";
          item.options = f.getOptions();
          item.multi = !!f.isMultiselect();
          item.value = f.getSelected() || [];
        } else { skipped++; return; }
        item.original = copyValue(item.value);
        out[name] = item;
      });
      return { fields: out, skipped: skipped };
    }
    function findBoxes(doc) {   // every box PDF.js shows, matched to a field that pdf-lib knows
      var list = [], seen = {}, chain = Promise.resolve();
      for (var n = 1; n <= doc.numPages; n++) {
        (function (n) {
          chain = chain.then(function () { return doc.getPage(n); }).then(function (page) {
            return page.getAnnotations({ intent: "display" }).then(function (notes) {
              notes.forEach(function (a) {
                if (a.subtype !== "Widget" || a.hidden || !a.rect || !fields[a.fieldName]) return;
                var f = fields[a.fieldName], w = { name: a.fieldName, page: n, rect: a.rect, option: "", size: 0, label: (a.alternativeText || "").trim() || f.label };
                if (a.defaultAppearanceData && a.defaultAppearanceData.fontSize) w.size = a.defaultAppearanceData.fontSize;
                if (f.type === "radio") {   // which choice this button stands for
                  var count = seen[a.fieldName] = (seen[a.fieldName] || 0) + 1;
                  w.option = f.options.indexOf(a.buttonValue) !== -1 ? a.buttonValue : f.options[count - 1];
                  if (w.option === undefined) return;
                }
                list.push(w);
              });
              if (progress && n % 5 === 0) progress.set(0.85 + 0.1 * n / doc.numPages);
            });
          });
        })(n);
      }
      return chain.then(function () { return list; });
    }
    function readCharacters() {   // the characters Helvetica can draw, found once
      if (charSet) return Promise.resolve();
      return PDFLib.PDFDocument.create().then(function (d) {
        return d.embedFont(PDFLib.StandardFonts.Helvetica);
      }).then(function (font) {
        charSet = {};
        font.getCharacterSet().forEach(function (cp) { charSet[cp] = true; });
      });
    }

    // Flattening deletes the boxes but pdf-lib can leave their entries in a page's annotation list, which some programs report as damage.
    function dropDeadAnnotations(doc) {
      doc.getPages().forEach(function (page) {
        var list = page.node.Annots();
        if (!list) return;
        for (var i = list.size() - 1; i >= 0; i--) {
          var item = list.get(i);
          if (item instanceof PDFLib.PDFRef && !doc.context.lookup(item)) list.remove(i);
        }
      });
    }

    // ---------- saving ----------
    async function save() {
      if (busy || !pdfBytes) return;
      var flat = flatten.checked, changed = changedNames();
      if (badNames().length || (!changed.length && !flat)) return;
      busy = true;
      hideResult();
      refresh();
      status.textContent = "Saving the filled form…";
      var started = Date.now();
      progress.show("load", "Saving the filled form…");
      try {
        var doc = await PDFLib.PDFDocument.load(pdfBytes, { updateMetadata: false });
        var form = doc.getForm();
        if (form.hasXFA()) form.deleteXFA();   // programs would show the XFA copy instead of the answers
        changed.forEach(function (name) {
          var f = form.getFieldMaybe(name), v = fields[name].value;
          if (!f) return;
          if (f instanceof PDFLib.PDFTextField) { if (v === "") f.setText(undefined); else f.setText(v); }
          else if (f instanceof PDFLib.PDFCheckBox) { if (v) f.check(); else f.uncheck(); }
          else if (f instanceof PDFLib.PDFRadioGroup) { if (v === "") f.clear(); else f.select(v); }
          else if (f instanceof PDFLib.PDFDropdown) { if (v === "") f.clear(); else f.select(v); }
          else if (f instanceof PDFLib.PDFOptionList) { if (!v.length) f.clear(); else f.select(v); }
        });
        progress.set(0.6, flat ? "Making the answers permanent…" : "Writing the new file…");
        await h.wait(0);
        if (flat) {
          form.flatten();
          dropDeadAnnotations(doc);
        }
        else form.updateFieldAppearances();
        var bytes = await doc.save({ updateFieldAppearances: false });
        await progress.finish(started);
        progress.hide();
        downloadUrl = URL.createObjectURL(new Blob([bytes], { type: "application/pdf" }));
        var name = fileName.replace(/\.pdf$/i, "") + "-filled.pdf";
        link.href = downloadUrl;
        link.download = name;
        link.textContent = "Download " + name;
        result.hidden = false;
        status.textContent = "Your PDF is ready: " + h.plural(pageCount, "page") + ", " + h.formatSize(bytes.length) + (flat ? ", answers made permanent." : ".");
        result.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "center" });
        link.focus({ preventScroll: true });
      } catch (err) {
        progress.hide();
        status.textContent = "The form could not be saved." + (err && err.message ? " (" + err.message + ")" : "");
      }
      busy = false;
      refresh();
    }
    run.addEventListener("click", save);

    // ---------- opening a file ----------
    function reset() {
      pdfBytes = null; fileSize = 0; pageCount = 0; fields = {}; widgets = []; fieldPages = []; bad = {}; drawn = null; ignored = 0;
      renderToken++;
      if (pdfDoc) { try { pdfDoc.destroy(); } catch (e) { /* already gone */ } pdfDoc = null; }
      layer.textContent = "";
      sheet.classList.remove("is-ready");
      flatten.checked = false;
      editor.hidden = true;
      run.hidden = true;
      clear.hidden = true;
      drop.hidden = false;
      status.removeAttribute("data-bad");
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
      var bytes = null, found = null;
      h.readBytes(file, function (loaded) { progress.set(0.5 * loaded / (file.size || 1)); }).then(function (buf) {
        bytes = new Uint8Array(buf);
        return PDFLib.PDFDocument.load(bytes, { updateMetadata: false });   // also checks that the file can be saved later (not protected)
      }).then(function (doc) {
        found = describe(doc.getForm());
        fields = found.fields;
        ignored = found.skipped;
        if (!names().length) throw new Error("no-fields");
        progress.set(0.6, "Preparing the pages…");
        return Promise.all([loadPdfJs(), readCharacters()]);
      }).then(function (got) {
        return got[0].getDocument({ data: bytes.slice(), cMapUrl: PDFJS + "cmaps/", cMapPacked: true, standardFontDataUrl: PDFJS + "standard_fonts/",
                                    wasmUrl: PDFJS + "wasm/", iccUrl: PDFJS + "iccs/", isEvalSupported: false, enableXfa: false }).promise;
      }).then(function (doc) {
        pdfDoc = doc;
        pageCount = doc.numPages;
        progress.set(0.85, "Finding the boxes…");
        return findBoxes(doc);
      }).then(function (list) {
        widgets = list;
        // a field that PDF.js could not place on a page cannot be filled in here
        Object.keys(fields).forEach(function (n) { if (!widgets.some(function (w) { return w.name === n; })) delete fields[n]; });
        if (!names().length) throw new Error("no-fields");
        fieldPages = [];
        widgets.forEach(function (w) { if (fieldPages.indexOf(w.page) === -1) fieldPages.push(w.page); });
        fieldPages.sort(function (a, b) { return a - b; });
        return progress.finish(started);
      }).then(function () {
        progress.hide();
        busy = false;
        pdfBytes = bytes;
        fileName = file.name;
        fileSize = file.size;
        drop.hidden = true;
        editor.hidden = false;
        run.hidden = false;
        clear.hidden = false;
        zoomSel.value = "1";
        showInput.max = String(pageCount);
        showInput.value = String(fieldPages[0]);
        status.textContent = ignored ? "Signature fields and buttons are not supported and were left out." : "";
        refresh();
        renderPage();
      }).catch(function (err) {
        progress.hide();
        busy = false;
        var text = String((err && err.name) || "") + " " + String((err && err.message) || "");
        var reason = " could not be opened as a PDF.";
        if (/no-fields/.test(text)) reason = " has no fillable boxes. It may be a scanned or flat form. Use Edit PDF to type onto the page instead.";
        else if (/encrypt|password/i.test(text)) reason = " is protected with a password, so it cannot be changed.";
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
