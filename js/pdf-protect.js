/* Protect PDF (tools/protect-pdf.html). The visitor chooses a PDF, then a permissions password (needed to lift the limits), an optional
   password to open the file, and what people may still do (print, copy, change, comment, fill in forms, rearrange pages). Protect PDF
   encrypts the file with AES-256 and gives a new PDF to download. Everything runs in the browser. Nothing is uploaded.

   - The encryption comes from a maintained pdf-lib fork (@cantoo/pdf-lib, js/vendor/pdf-lib-cantoo.esm.min.js, MIT). The plain pdf-lib
     used by the other tools cannot encrypt. The fork is loaded as a module only when a file is chosen, so it does not replace the
     global PDFLib that the other scripts use.
   - Reading by screen readers is always allowed (contentAccessibility), so a protected file stays usable for blind visitors.

   Registers the "protect" starter in window.PdfToolStarters; js/pdf-tools.js (loaded after this file) starts it. */
(function () {
  "use strict";
  var me = document.currentScript;
  var LIB = new URL("vendor/pdf-lib-cantoo.esm.min.js", me ? me.src : location.href).href;

  window.PdfToolStarters = window.PdfToolStarters || {};
  window.PdfToolStarters.protect = start;

  var libPromise = null;
  function loadLib() {
    if (!libPromise) {
      libPromise = import(LIB);
      libPromise.catch(function () { libPromise = null; });   // allow another try after a network problem
    }
    return libPromise;
  }

  function start(box, h) {
    var $ = function (sel) { return box.querySelector(sel); };
    var input = $("[data-input]"), pick = $("[data-pick]"), drop = $("[data-drop]");
    var editor = $("[data-editor]"), summary = $("[data-summary]");
    var ownerInput = $("[data-owner]"), userInput = $("[data-user]"), showBox = $("[data-show]"), printSel = $("[data-print]");
    var copyBox = $("[data-copy]"), modifyBox = $("[data-modify]"), annotateBox = $("[data-annotate]"), formsBox = $("[data-forms]"), assembleBox = $("[data-assemble]");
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

    // The permissions the visitor has chosen, in the form the library wants.
    function permissions() {
      return {
        printing: printSel.value === "high" ? "highResolution" : printSel.value === "low" ? "lowResolution" : false,
        copying: copyBox.checked, modifying: modifyBox.checked, annotating: annotateBox.checked,
        fillingForms: formsBox.checked, documentAssembly: assembleBox.checked,
        contentAccessibility: true
      };
    }
    // A message when the file cannot be protected yet, or an empty string when all is well.
    function problem() {
      var owner = ownerInput.value, user = userInput.value;
      if (!owner) return "Type a permissions password.";
      if (user && user === owner) return "Use two different passwords. With the same one, everyone who opens the file gets full control.";
      var p = permissions();
      var limited = p.printing !== "highResolution" || !p.copying || !p.modifying || !p.annotating || !p.fillingForms || !p.documentAssembly;
      if (!user && !limited) return "Nothing would be limited. Untick at least one box, or type a password to open.";
      return "";
    }

    function refresh() {
      var msg = problem();
      summary.textContent = fileName + ": " + h.plural(pageCount, "page") + ", " + h.formatSize(fileSize) + ".";
      status.textContent = busy ? status.textContent : (msg && (ownerInput.value || userInput.value) ? msg : status.textContent);
      run.disabled = busy || !pdfBytes || !!msg;
    }
    function changed() {
      hideResult();
      status.textContent = "";
      refresh();
    }
    [ownerInput, userInput].forEach(function (el) { el.addEventListener("input", changed); });
    [printSel, copyBox, modifyBox, annotateBox, formsBox, assembleBox].forEach(function (el) { el.addEventListener("change", changed); });
    showBox.addEventListener("change", function () {
      ownerInput.type = userInput.type = showBox.checked ? "text" : "password";
    });

    // ---------- saving ----------
    async function save() {
      if (busy || !pdfBytes) return;
      var msg = problem();
      if (msg) { status.textContent = msg; return; }
      busy = true;
      hideResult();
      run.disabled = true;
      status.textContent = "Locking the file…";
      var started = Date.now();
      progress.show("load", "Locking the file…");
      try {
        var lib = await loadLib();
        progress.set(0.3);
        await h.wait(0);
        var doc = await lib.PDFDocument.load(pdfBytes);
        doc.encrypt({ userPassword: userInput.value, ownerPassword: ownerInput.value, permissions: permissions() });
        progress.set(0.6, "Writing the new file…");
        await h.wait(0);
        var bytes = await doc.save();
        await progress.finish(started);
        progress.hide();
        downloadUrl = URL.createObjectURL(new Blob([bytes], { type: "application/pdf" }));
        var name = fileName.replace(/\.pdf$/i, "") + "-protected.pdf";
        link.href = downloadUrl;
        link.download = name;
        link.textContent = "Download " + name;
        result.hidden = false;
        status.textContent = "Your PDF is protected: " + h.plural(pageCount, "page") + ", " + h.formatSize(bytes.length) + ". Keep your passwords safe: they cannot be recovered.";
        result.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "center" });
        link.focus({ preventScroll: true });
      } catch (err) {
        progress.hide();
        status.textContent = "The file could not be protected." + (err && err.message ? " (" + err.message + ")" : "");
      }
      busy = false;
      run.disabled = !!problem();
    }
    run.addEventListener("click", save);

    // ---------- opening a file ----------
    function reset() {
      pdfBytes = null; pageCount = 0; fileSize = 0;
      ownerInput.value = userInput.value = "";
      showBox.checked = false;
      ownerInput.type = userInput.type = "password";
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
      h.readBytes(file, function (loaded) { progress.set(0.7 * loaded / (file.size || 1)); }).then(function (buf) {
        bytes = new Uint8Array(buf);
        progress.set(0.8, "Checking the file…");
        return loadLib();
      }).then(function (lib) {
        return lib.PDFDocument.load(bytes);   // fails for a file that is already protected with a password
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
        ownerInput.focus({ preventScroll: true });
      }).catch(function (err) {
        progress.hide();
        busy = false;
        var text = String((err && err.name) || "") + " " + String((err && err.message) || "");
        var reason = " could not be opened as a PDF.";
        if (/encrypt|password/i.test(text)) reason = " is already protected with a password, so it cannot be changed here.";
        else if (/import|module|fetch|network/i.test(text)) reason = ": the locking tool could not be loaded. Check your connection and try again.";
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
