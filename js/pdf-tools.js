/* PDF tools (pages under /tools/). Everything runs in the visitor's browser with the pdf-lib library (js/vendor/pdf-lib.min.js).
   The files are read into memory, changed there and saved as a new download. Nothing is uploaded.
   Each tool box is <div class="pdf-tool" data-tool="NAME" hidden>; this script shows the box and starts the matching tool.
   Tools so far: merge. */
(function () {
  "use strict";
  var boxes = document.querySelectorAll(".pdf-tool");
  if (!boxes.length) return;

  var STARTERS = { merge: startMerge };

  function isPdf(file) {
    return file.type === "application/pdf" || /\.pdf$/i.test(file.name);
  }

  function readBytes(file) {
    if (file.arrayBuffer) return file.arrayBuffer();
    return new Promise(function (resolve, reject) {
      var reader = new FileReader();
      reader.onload = function () { resolve(reader.result); };
      reader.onerror = function () { reject(reader.error); };
      reader.readAsArrayBuffer(file);
    });
  }

  function formatSize(bytes) {
    if (bytes < 1024) return bytes + " bytes";
    if (bytes < 1024 * 1024) return Math.round(bytes / 1024) + " KB";
    return (bytes / (1024 * 1024)).toFixed(1) + " MB";
  }

  function plural(n, word) {
    return n + " " + word + (n === 1 ? "" : "s");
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
    var files = [];      // { id, name, size, bytes, pages }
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
        li.appendChild(name); li.appendChild(meta); li.appendChild(actions);
        list.appendChild(li);
      });
      var total = files.reduce(function (sum, f) { return sum + f.pages; }, 0);
      summary.textContent = files.length ? plural(files.length, "file") + ", " + plural(total, "page") + " in total." : "";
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
      status.textContent = pdfs.length ? "Reading files…" : "";
      var chain = Promise.resolve();
      pdfs.forEach(function (file) {
        chain = chain.then(function () {
          return readBytes(file).then(function (bytes) {
            return PDFLib.PDFDocument.load(bytes).then(function (doc) {
              files.push({ id: nextId++, name: file.name, size: file.size, bytes: bytes, pages: doc.getPageCount() });
            });
          }).catch(function (err) {
            var locked = err && /encrypt/i.test(String(err.name || "") + " " + String(err.message || ""));
            problems.push(file.name + (locked ? " is protected with a password, so it cannot be merged." : " could not be read as a PDF."));
          });
        });
      });
      chain.then(function () {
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
      var out;
      var step = Promise.resolve();
      step = step.then(function () { return PDFLib.PDFDocument.create(); }).then(function (doc) { out = doc; });
      files.forEach(function (f, i) {
        step = step.then(function () {
          status.textContent = "Adding file " + (i + 1) + " of " + files.length + "…";
          return PDFLib.PDFDocument.load(f.bytes);
        }).then(function (src) {
          return out.copyPages(src, src.getPageIndices());
        }).then(function (pages) {
          pages.forEach(function (p) { out.addPage(p); });
        });
      });
      step.then(function () { return out.save(); }).then(function (bytes) {
        downloadUrl = URL.createObjectURL(new Blob([bytes], { type: "application/pdf" }));
        link.href = downloadUrl;
        status.textContent = "Done. Your merged PDF has " + plural(out.getPageCount(), "page") + " (" + formatSize(bytes.length) + ").";
        result.hidden = false;
        busy = false;
        render();
        link.focus();
      }).catch(function () {
        busy = false;
        status.textContent = "Something went wrong while merging. Check that each file opens in a PDF viewer, then try again.";
        render();
      });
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
    start(box);
  });
})();
