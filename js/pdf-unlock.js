/* Unlock PDF (tools/unlock-pdf.html). The visitor chooses a password-protected PDF and types its password. Unlock PDF opens the file
   with that password and saves a copy without a password. Everything runs in the browser. Nothing is uploaded.

   - Uses the pdf-lib fork @cantoo/pdf-lib (js/vendor/pdf-lib-cantoo.esm.min.js), loaded as a module only when a file is chosen.
   - A file that is not protected, or that opens without a password (it only limits copying or editing), is not changed. The tool needs
     the visitor to know a password that the file asks for.

   Registers the "unlock" starter in window.PdfToolStarters; js/pdf-tools.js (loaded after this file) starts it. */
(function () {
  "use strict";
  var me = document.currentScript;
  var LIB = new URL("vendor/pdf-lib-cantoo.esm.min.js", me ? me.src : location.href).href;

  window.PdfToolStarters = window.PdfToolStarters || {};
  window.PdfToolStarters.unlock = start;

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
    var passInput = $("[data-pass]"), showBox = $("[data-show]");
    var run = $("[data-run]"), clear = $("[data-clear]"), status = $("[data-status]");
    var result = $("[data-result]"), link = $("[data-download]");
    var progress = h.makeProgress(box);

    var fileName = "", pdfBytes = null, fileSize = 0;
    var busy = false, downloadUrl = null;
    var reduceMotion = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);

    function hideResult() {
      result.hidden = true;
      if (downloadUrl) { URL.revokeObjectURL(downloadUrl); downloadUrl = null; }
    }
    function refresh() {
      summary.textContent = fileName + ": protected with a password, " + h.formatSize(fileSize) + ".";
      run.disabled = busy || !pdfBytes || !passInput.value;
    }
    passInput.addEventListener("input", function () { hideResult(); status.textContent = ""; refresh(); });
    passInput.addEventListener("keydown", function (e) { if (e.key === "Enter" && !run.disabled) { e.preventDefault(); save(); } });
    showBox.addEventListener("change", function () { passInput.type = showBox.checked ? "text" : "password"; });

    // ---------- saving ----------
    async function save() {
      if (busy || !pdfBytes || !passInput.value) return;
      busy = true;
      hideResult();
      run.disabled = true;
      status.textContent = "Unlocking…";
      var started = Date.now();
      progress.show("load", "Unlocking…");
      try {
        var lib = await loadLib();
        progress.set(0.3);
        await h.wait(0);
        var doc;
        try {
          doc = await lib.PDFDocument.load(pdfBytes, { password: passInput.value });
        } catch (err) {
          progress.hide();
          busy = false;
          status.textContent = "That password is not right. Check the capital letters and try again.";
          refresh();
          passInput.focus();
          return;
        }
        progress.set(0.6, "Writing the new file…");
        await h.wait(0);
        var bytes = await doc.save();
        await progress.finish(started);
        progress.hide();
        downloadUrl = URL.createObjectURL(new Blob([bytes], { type: "application/pdf" }));
        var name = fileName.replace(/\.pdf$/i, "") + "-unlocked.pdf";
        link.href = downloadUrl;
        link.download = name;
        link.textContent = "Download " + name;
        result.hidden = false;
        status.textContent = "Your PDF is unlocked: " + h.plural(doc.getPageCount(), "page") + ", " + h.formatSize(bytes.length) + ". It opens without a password.";
        result.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "center" });
        link.focus({ preventScroll: true });
      } catch (err) {
        progress.hide();
        status.textContent = "The file could not be unlocked." + (err && err.message ? " (" + err.message + ")" : "");
      }
      busy = false;
      refresh();
    }
    run.addEventListener("click", save);

    // ---------- opening a file ----------
    function reset() {
      pdfBytes = null; fileSize = 0;
      passInput.value = "";
      showBox.checked = false;
      passInput.type = "password";
      editor.hidden = true;
      run.hidden = true;
      clear.hidden = true;
      drop.hidden = false;
      hideResult();
    }
    // Checks the file: not protected, protected but opens without a password (limits only), or needs a password (what this tool is for).
    function loadFile(file) {
      if (busy) return;
      if (!h.isPdf(file)) { status.textContent = file.name + " is not a PDF file."; return; }
      reset();
      busy = true;
      status.textContent = "Opening " + file.name + "…";
      var started = Date.now();
      progress.show("load", "Loading into your browser…");
      var bytes = null, kind = "";
      h.readBytes(file, function (loaded) { progress.set(0.7 * loaded / (file.size || 1)); }).then(function (buf) {
        bytes = new Uint8Array(buf);
        progress.set(0.8, "Checking the file…");
        return loadLib();
      }).then(function (lib) {
        return lib.PDFDocument.load(bytes, { ignoreEncryption: true }).then(function (doc) {
          if (!doc.isEncrypted) { kind = "plain"; return; }
          return lib.PDFDocument.load(bytes, { password: "" }).then(function () { kind = "limits"; }, function () { kind = "password"; });   // an empty password is tried on purpose
        });
      }).then(function () { return progress.finish(started); }).then(function () {
        progress.hide();
        busy = false;
        if (kind !== "password") {
          reset();
          status.textContent = file.name + (kind === "plain"
            ? " is not protected with a password, so there is nothing to unlock."
            : " opens without a password. It only limits things such as copying or editing, and this tool does not change that.");
          return;
        }
        pdfBytes = bytes;
        fileName = file.name;
        fileSize = file.size;
        drop.hidden = true;
        editor.hidden = false;
        run.hidden = false;
        clear.hidden = false;
        status.textContent = "";
        refresh();
        passInput.focus({ preventScroll: true });
      }).catch(function (err) {
        progress.hide();
        busy = false;
        var text = String((err && err.name) || "") + " " + String((err && err.message) || "");
        var reason = " could not be opened as a PDF.";
        if (/import|module|fetch|network/i.test(text)) reason = ": the unlocking tool could not be loaded. Check your connection and try again.";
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
