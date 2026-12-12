/* Edit PDF Properties (tools/pdf-properties.html). The visitor chooses a PDF; the boxes show its title, author, subject and keywords.
   Save properties writes the changed values into the file's information entries and gives a new PDF to download. Everything runs in the
   browser. Nothing is uploaded.

   - A box left empty removes that property from the file.
   - Keywords are kept as the one line the visitor typed (pdf-lib would join a list with spaces, so the line is passed as one item).
   - The file is loaded with updateMetadata: false, so pdf-lib does not change the Producer and the dates behind the visitor's back.
   - A file may also hold an XMP copy of the details (the catalogue's /Metadata). Programs such as Acrobat prefer it, so an old title there
     would hide the new one. It is removed when present.
   - The pages are not touched.

   Registers the "properties" starter in window.PdfToolStarters; js/pdf-tools.js (loaded after this file) starts it. */
(function () {
  "use strict";
  var FIELDS = ["title", "author", "subject", "keywords"];
  var KEYS = { title: "Title", author: "Author", subject: "Subject", keywords: "Keywords" };

  window.PdfToolStarters = window.PdfToolStarters || {};
  window.PdfToolStarters.properties = start;

  function clean(text) { return String(text || "").replace(/[\u0000-\u001f]+/g, " ").replace(/\s+/g, " ").trim(); }

  function start(box, h) {
    var $ = function (sel) { return box.querySelector(sel); };
    var input = $("[data-input]"), pick = $("[data-pick]"), drop = $("[data-drop]");
    var editor = $("[data-editor]"), summary = $("[data-summary]"), undo = $("[data-undo]");
    var inputs = {};
    FIELDS.forEach(function (f) { inputs[f] = $('[data-field="' + f + '"]'); });
    var run = $("[data-run]"), clear = $("[data-clear]"), status = $("[data-status]");
    var result = $("[data-result]"), link = $("[data-download]");
    var progress = h.makeProgress(box);

    var fileName = "", pdfBytes = null, fileSize = 0, pageCount = 0, original = {};
    var busy = false, downloadUrl = null;
    var reduceMotion = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);

    function hideResult() {
      result.hidden = true;
      if (downloadUrl) { URL.revokeObjectURL(downloadUrl); downloadUrl = null; }
    }
    function values() {
      var v = {};
      FIELDS.forEach(function (f) { v[f] = clean(inputs[f].value); });
      return v;
    }
    function isChanged() {
      var v = values();
      return FIELDS.some(function (f) { return v[f] !== original[f]; });
    }
    function refresh() {
      summary.textContent = fileName + ": " + h.plural(pageCount, "page") + ", " + h.formatSize(fileSize) + ". " +
        (isChanged() ? "You have changed the properties." : "Change a property to save a new file.");
      run.disabled = busy || !pdfBytes || !isChanged();
      undo.disabled = !isChanged();
    }
    FIELDS.forEach(function (f) {
      inputs[f].addEventListener("input", function () { hideResult(); status.textContent = ""; refresh(); });
      inputs[f].addEventListener("keydown", function (e) { if (e.key === "Enter" && !run.disabled) { e.preventDefault(); save(); } });
    });
    undo.addEventListener("click", function () {
      FIELDS.forEach(function (f) { inputs[f].value = original[f]; });
      hideResult();
      status.textContent = "";
      refresh();
    });

    // ---------- saving ----------
    async function save() {
      if (busy || !pdfBytes || !isChanged()) return;
      var v = values();
      busy = true;
      hideResult();
      refresh();
      status.textContent = "Saving the properties…";
      var started = Date.now();
      progress.show("load", "Saving the properties…");
      try {
        var doc = await PDFLib.PDFDocument.load(pdfBytes, { updateMetadata: false });
        var info = doc.context.lookup(doc.context.trailerInfo.Info, PDFLib.PDFDict);
        FIELDS.forEach(function (f) {
          if (v[f] === original[f]) return;   // a property that was not changed is left exactly as it was
          if (v[f] === "") { if (info) info.delete(PDFLib.PDFName.of(KEYS[f])); return; }
          if (f === "title") doc.setTitle(v[f]);
          else if (f === "author") doc.setAuthor(v[f]);
          else if (f === "subject") doc.setSubject(v[f]);
          else doc.setKeywords([v[f]]);
        });
        doc.catalog.delete(PDFLib.PDFName.of("Metadata"));   // the XMP copy, if there is one (see the note at the top)
        progress.set(0.7, "Writing the new file…");
        await h.wait(0);
        var bytes = await doc.save();
        await progress.finish(started);
        progress.hide();
        downloadUrl = URL.createObjectURL(new Blob([bytes], { type: "application/pdf" }));
        var name = fileName.replace(/\.pdf$/i, "") + "-properties.pdf";
        link.href = downloadUrl;
        link.download = name;
        link.textContent = "Download " + name;
        result.hidden = false;
        status.textContent = "Your PDF is ready: " + h.plural(pageCount, "page") + ", " + h.formatSize(bytes.length) + ".";
        result.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "center" });
        link.focus({ preventScroll: true });
      } catch (err) {
        progress.hide();
        status.textContent = "The properties could not be saved." + (err && err.message ? " (" + err.message + ")" : "");
      }
      busy = false;
      refresh();
    }
    run.addEventListener("click", save);

    // ---------- opening a file ----------
    function reset() {
      pdfBytes = null; fileSize = 0; pageCount = 0; original = {};
      FIELDS.forEach(function (f) { inputs[f].value = ""; });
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
      var bytes = null, doc = null;
      h.readBytes(file, function (loaded) { progress.set(0.7 * loaded / (file.size || 1)); }).then(function (buf) {
        bytes = new Uint8Array(buf);
        return PDFLib.PDFDocument.load(bytes, { updateMetadata: false });   // also checks that the file can be saved later (not protected)
      }).then(function (d) {
        doc = d;
        return progress.finish(started);
      }).then(function () {
        progress.hide();
        busy = false;
        pdfBytes = bytes;
        fileName = file.name;
        fileSize = file.size;
        pageCount = doc.getPageCount();
        original = { title: clean(doc.getTitle()), author: clean(doc.getAuthor()), subject: clean(doc.getSubject()), keywords: clean(doc.getKeywords()) };
        FIELDS.forEach(function (f) { inputs[f].value = original[f]; });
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
