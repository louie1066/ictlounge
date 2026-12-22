/* E-book Converter, part 3: the page (tools/ebook-converter.html). Opens the chosen book with js/ebook-read.js, makes the new file with
   js/ebook-write.js, and offers it as a download or sends a copy to a device:
   - Share: the phone's own share sheet (navigator.share), shown only if this browser can share this type of file.
   - Save to my e-reader: a "save as" window (showSaveFilePicker, Chrome and Edge on computers) to pick a folder on a plugged-in e-reader.
   - Send to Kindle: downloads the file and opens Amazon's page, for the formats that page accepts.
   - Email to my Kindle: downloads the file and opens an email addressed to the Kindle. A web page cannot attach the file, so the user does.
   Registers the "ebook" starter in window.PdfToolStarters; js/pdf-tools.js (loaded after this file) starts it. */
(function () {
  "use strict";
  window.PdfToolStarters = window.PdfToolStarters || {};
  window.PdfToolStarters.ebook = start;

  var TYPES = {
    epub: ["EPUB", "application/epub+zip"], mobi: ["MOBI", "application/x-mobipocket-ebook"], pdf: ["PDF", "application/pdf"],
    fb2: ["FB2", "application/x-fictionbook+xml"], txt: ["TXT", "text/plain"], html: ["HTML", "text/html"], azw3: ["AZW3", ""]
  };
  var KINDLE = ["epub", "pdf", "txt", "html"];      // what Send to Kindle takes (it stopped taking MOBI)
  var KINDLE_MAX = 200 * 1024 * 1024;
  var EMAIL_MAX = 50 * 1024 * 1024;               // Amazon's limit for one email

  function start(box, h) {
    var $ = function (sel) { return box.querySelector(sel); };
    var input = $("[data-input]"), pick = $("[data-pick]"), drop = $("[data-drop]"), hint = $(".pdf-hint"), summary = $("[data-summary]"), fields = $("[data-fields]");
    var title = $("[data-title]"), author = $("[data-author]"), format = $("[data-format]"), paper = $("[data-paper]"), paperBox = $("[data-paper-box]");
    var run = $("[data-run]"), clear = $("[data-clear]"), status = $("[data-status]"), done = $("[data-done]"), made = $("[data-made]"), link = $("[data-download]"), sent = $("[data-sent]");
    var progress = h.makeProgress(box), mail = $("[data-mail]"), book = null, result = null, busy = false;

    function way(name, show) { $('[data-way="' + name + '"]').hidden = !show; }
    function forget() { if (result) { URL.revokeObjectURL(result.url); result = null; } done.hidden = true; sent.textContent = ""; }

    function reset() {
      forget(); book = null; input.value = ""; summary.textContent = ""; status.textContent = "";
      fields.hidden = true; clear.hidden = true; run.disabled = true; drop.hidden = false; hint.hidden = false;
    }

    function fail(err, words) {
      if (window.console && !(err && err.friendly)) { console.error(err); }
      status.textContent = err && err.friendly ? err.message : words;
    }

    async function openFile(file) {
      if (!file || busy) { return; }
      reset(); busy = true; drop.hidden = true; hint.hidden = true;
      var began = Date.now();
      progress.show("load", "Opening " + file.name);
      try {
        var bytes = new Uint8Array(await h.readBytes(file));
        book = await window.EbookRead.open(file, bytes, function (f, text) { progress.set(f * 0.95, text); });
        await progress.finish(began);
        var name = file.name.replace(/\.[^.]+$/, "").replace(/[_]+/g, " ");
        title.value = book.title || name; author.value = book.author;
        summary.textContent = file.name + " (" + TYPES[book.kind][0] + ", " + h.formatSize(file.size) + ")";
        status.textContent = book.scanned ? "This looks like a scanned PDF. Its pages will be kept as pictures." : "";
        Array.prototype.forEach.call(format.options, function (o) { o.disabled = o.value === book.kind; });   // no point making the same format again
        format.value = book.kind === "epub" ? "mobi" : "epub";
        showPaper();
        fields.hidden = false; clear.hidden = false; run.disabled = false;
      } catch (err) {
        reset();
        fail(err, "This book could not be opened. It may be damaged, or too big for this device.");
      }
      progress.hide(); busy = false;
    }

    function showPaper() { paperBox.hidden = format.value !== "pdf"; }

    async function convert() {
      if (!book || busy) { return; }
      busy = true; forget(); run.disabled = true; clear.hidden = true; fields.hidden = true; status.textContent = "";
      var kind = format.value, began = Date.now();
      progress.show("ebook", "Starting");
      try {
        book.title = window.EbookRead.tidy(title.value) || "Untitled book"; book.author = window.EbookRead.tidy(author.value);
        var bytes = await window.EbookWrite.make(kind, book, { paper: paper.value }, function (f, text) { progress.set(f * 0.95, text); });
        await progress.finish(began + 1700);   // a small book is done in a blink: let the picture play one full turn (about 3.4 s)
        var name = book.title.replace(/[\\\/:*?"<>|\u0000-\u001f]+/g, " ").replace(/\s+/g, " ").trim().slice(0, 80).replace(/[. ]+$/, "") || "book";
        var file = new File([bytes], name + "." + kind, { type: TYPES[kind][1] });
        result = { file: file, kind: kind, url: URL.createObjectURL(file) };
        link.href = result.url; link.download = file.name; link.textContent = "Download " + TYPES[kind][0];
        made.textContent = file.name + " (" + h.formatSize(file.size) + ")";
        var can = false; try { can = !!(navigator.canShare && navigator.canShare({ files: [file] })); } catch (e) { /* cannot share */ }
        way("share", can); way("usb", !!window.showSaveFilePicker); way("usbhelp", !window.showSaveFilePicker);
        var kindle = KINDLE.indexOf(kind) >= 0 && file.size < KINDLE_MAX;
        way("kindle", kindle); way("email", KINDLE.indexOf(kind) >= 0 && file.size < EMAIL_MAX); way("nokindle", KINDLE.indexOf(kind) < 0);
        done.hidden = false;
        status.textContent = "Finished.";
      } catch (err) {
        fail(err, "This book could not be converted. Try a different format.");
      }
      progress.hide(); fields.hidden = false; run.disabled = false; clear.hidden = false; busy = false;
      if (!done.hidden) { done.scrollIntoView({ block: "nearest", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }); }
    }

    $("[data-share]").addEventListener("click", function () {
      sent.textContent = "";
      navigator.share({ files: [result.file], title: book.title }).then(function () { sent.textContent = "Shared."; })
        .catch(function (e) { if (e.name !== "AbortError") { sent.textContent = "This device could not share the book. Press Download instead."; } });
    });

    $("[data-usb]").addEventListener("click", async function () {
      sent.textContent = "";
      try {
        var place = await window.showSaveFilePicker({ suggestedName: result.file.name, id: "ereader" });
        sent.textContent = "Saving. Do not unplug the e-reader yet.";
        var out = await place.createWritable();
        await out.write(result.file); await out.close();
        sent.textContent = "Saved. Eject the e-reader safely on your computer, then unplug it.";
      } catch (e) {
        sent.textContent = e.name === "AbortError" ? "" : "The book could not be saved there. Check that the e-reader is plugged in and has free space, then try again.";
      }
    });

    $("[data-kindle]").addEventListener("click", function () { link.click(); });   // the link itself opens Amazon's page

    function emailKindle() {
      var to = mail.value.trim();
      if (!to || !mail.checkValidity()) { sent.textContent = "Type your Kindle email address first, such as name@kindle.com."; mail.focus(); return; }
      link.click();   // save the file first, so it is ready to attach
      var message = "Attach this file from your Downloads folder, then send: " + result.file.name;
      var url = "mailto:" + encodeURIComponent(to).replace(/%40/g, "@") + "?subject=" + encodeURIComponent(book.title) + "&body=" + encodeURIComponent(message);
      sent.textContent = "Saved. Attach " + result.file.name + " to the email that opens. If no email opens, write one yourself to " + to + ".";
      setTimeout(function () { window.location.href = url; }, 400);   // give the download a moment to start
    }

    $("[data-email]").addEventListener("click", emailKindle);
    mail.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); emailKindle(); } });

    pick.addEventListener("click", function () { input.click(); });
    input.addEventListener("change", function () { openFile(input.files[0]); });
    run.addEventListener("click", convert);
    clear.addEventListener("click", function () { reset(); pick.focus(); });
    format.addEventListener("change", function () { showPaper(); forget(); status.textContent = ""; });
    ["dragenter", "dragover"].forEach(function (t) { drop.addEventListener(t, function (e) { e.preventDefault(); drop.classList.add("is-over"); }); });
    ["dragleave", "drop"].forEach(function (t) { drop.addEventListener(t, function (e) { e.preventDefault(); drop.classList.remove("is-over"); }); });
    drop.addEventListener("drop", function (e) { openFile(e.dataTransfer.files[0]); });
  }
})();
